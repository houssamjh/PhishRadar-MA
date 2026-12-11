#!/usr/bin/env python3
"""
capture_kit.py - passive, evidence-grade capture of a cloaked mobile phishing page.

Built for the "JY" kit seen on govma.cc: the HTTP response is only a loader (spinner).
After a SHA-256 proof-of-work, the real phishing page (HTML, CSS, JS) is pushed over a
WebSocket in `page_content` / `asset_content` messages. This script loads the page ONCE in
Playwright WebKit with an iPhone profile (Safari sends no Sec-CH-UA client hints, so the
fingerprint stays consistent), lets the kit's own JavaScript run, and records everything.
It never clicks, types or submits anything on its own.

Output folder (one per run):
  page.har              HAR with response bodies embedded
  websocket.jsonl       every WebSocket frame sent/received, timestamped (HAR does not hold these)
  ws_extracted/         page_content and asset_content payloads split into .html/.css/.js files
  console.jsonl         the page's console output, including [Bootstrap] and [JYHOOK] lines
  responses/            every HTTP response body as a file, plus responses/index.jsonl
  dom.html              rendered DOM after the wait
  inline_scripts/       each inline <script> as its own .js file
  globals.json          window.__* variables (__TPL__, __WS_POW_SEED__, __CE_TAG__, ...)
  screenshot.png        full-page screenshot
  manifest.json         UTC start/end, profile, egress IP (optional), kit session ID and the
                        time decoded from it, SHA-256 of every file

Install: see tools/README.md (Windows-native Python is the easiest path for WebKit).

Run from a Moroccan mobile-data connection (phone hotspot), ideally in a disposable VM:
  python capture_kit.py https://govma.cc/ --wait 90 --check-ip
"""
import argparse
import hashlib
import json
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

PREFERRED_DEVICES = ["iPhone 15 Pro", "iPhone 14", "iPhone 13"]

# Logs what the kit encrypts BEFORE encryption: the bootstrap exposes pure-JS helpers
# (__jyAesGcmEncrypt, __jyRsaOaepEncrypt, __jyImportRsaSpki) and the page may also use WebCrypto.
HOOK_JS = r"""
(() => {
  const dec = new TextDecoder('utf-8', { fatal: false });
  const desc = (a) => {
    try {
      if (a instanceof ArrayBuffer) a = new Uint8Array(a);
      if (ArrayBuffer.isView(a)) {
        const u = new Uint8Array(a.buffer, a.byteOffset, a.byteLength);
        const hex = Array.from(u.slice(0, 64)).map(b => b.toString(16).padStart(2, '0')).join('');
        return { len: u.length, hex64: hex, utf8: dec.decode(u).slice(0, 4000) };
      }
      if (a && typeof a === 'object') return { obj: Object.keys(a).slice(0, 10) };
      return String(a).slice(0, 4000);
    } catch (e) { return '[unreadable]'; }
  };
  const log = (fn, args) => { try { console.log('[JYHOOK] ' + JSON.stringify({ fn, args: args.map(desc) })); } catch (e) {} };
  ['__jyAesGcmEncrypt', '__jyRsaOaepEncrypt', '__jyImportRsaSpki'].forEach((name) => {
    let fn;
    Object.defineProperty(window, name, {
      configurable: true,
      get() { return fn; },
      set(v) { fn = typeof v === 'function' ? function (...args) { log(name, args); return v.apply(this, args); } : v; },
    });
  });
  try {
    const proto = window.SubtleCrypto && SubtleCrypto.prototype;
    if (proto && proto.encrypt) {
      const orig = proto.encrypt;
      proto.encrypt = function (alg, key, data) { log('subtle.encrypt:' + (alg && alg.name), [data]); return orig.call(this, alg, key, data); };
    }
    if (proto && proto.importKey) {
      const origI = proto.importKey;
      proto.importKey = function (fmt, keyData, alg, ext, usages) { log('subtle.importKey:' + fmt + ':' + (alg && alg.name), [keyData]); return origI.call(this, fmt, keyData, alg, ext, usages); };
    }
  } catch (e) {}
})();
"""


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_name(url: str, idx: int) -> str:
    p = urlparse(url)
    tail = (p.path.rstrip("/").split("/")[-1] or "root")[:60]
    tail = re.sub(r"[^A-Za-z0-9._-]", "_", tail)
    return f"{idx:04d}_{p.netloc.replace(':', '_')}_{tail}"


def egress_ip():
    # One request to a public IP echo service, so the report can state the vantage point.
    try:
        with urllib.request.urlopen("https://api.ipify.org?format=json", timeout=10) as r:
            return json.loads(r.read().decode()).get("ip")
    except Exception as e:  # noqa: BLE001
        return f"unknown ({e.__class__.__name__})"


def decode_uid(uid):
    """The kit builds _jy_uid as 'u_' + random base36 + Date.now() in base36 (8 chars in 2026)."""
    try:
        ms = int(uid[-8:], 36)
        return datetime.fromtimestamp(ms / 1000, timezone.utc).isoformat(timespec="milliseconds")
    except Exception:  # noqa: BLE001
        return None


def extract_ws(out: Path):
    """Split page_content / asset_content payloads out of websocket.jsonl into readable files."""
    src = out / "websocket.jsonl"
    dst = out / "ws_extracted"
    dst.mkdir(exist_ok=True)
    counts, n = {}, 0
    for line in src.read_text(encoding="utf-8").splitlines():
        try:
            entry = json.loads(line)
            msg = json.loads(entry.get("text", ""))
        except Exception:  # noqa: BLE001
            continue
        mtype = msg.get("type", "?")
        key = f"{entry.get('dir', '?')}:{mtype}"
        counts[key] = counts.get(key, 0) + 1
        payload = msg.get("payload") or {}
        if entry.get("dir") != "recv" or not isinstance(payload, dict):
            continue
        n += 1
        if mtype == "page_content":
            for field, ext in (("html", "html"), ("css", "css"), ("js", "js")):
                if payload.get(field):
                    (dst / f"{n:03d}_page_content.{ext}").write_text(payload[field], encoding="utf-8")
            meta = {k: v for k, v in payload.items() if k not in ("html", "css", "js")}
            (dst / f"{n:03d}_page_content.meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
        elif mtype == "asset_content":
            for name, asset in payload.items():
                if isinstance(asset, dict):
                    for field in ("css", "js"):
                        if asset.get(field):
                            (dst / f"{n:03d}_{name}.{field}").write_text(asset[field], encoding="utf-8")
    (dst / "message_types.json").write_text(json.dumps(counts, indent=2), encoding="utf-8")
    return counts


def main():
    ap = argparse.ArgumentParser(description="Passive capture of a cloaked mobile phishing page")
    ap.add_argument("url", help="target URL, e.g. https://govma.cc/")
    ap.add_argument("--out", default=None, help="output folder (default: capture_<host>_<utc>)")
    ap.add_argument("--wait", type=int, default=90, help="seconds to stay on the page after load (default 90)")
    ap.add_argument("--headed", action="store_true", help="show the browser window")
    ap.add_argument("--check-ip", action="store_true", help="record the egress IP via api.ipify.org")
    args = ap.parse_args()

    host = urlparse(args.url).netloc or "target"
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = Path(args.out or f"capture_{host.replace(':', '_')}_{stamp}")
    (out / "responses").mkdir(parents=True, exist_ok=True)
    (out / "inline_scripts").mkdir(exist_ok=True)

    manifest = {"target": args.url, "started_utc": utc_now(), "tool": "capture_kit.py",
                "actions": "page load only; no clicks, no typing, no form submission by the script"}
    if args.check_ip:
        manifest["egress_ip"] = egress_ip()

    ws_log = (out / "websocket.jsonl").open("w", encoding="utf-8")
    console_log = (out / "console.jsonl").open("w", encoding="utf-8")
    resp_index = (out / "responses" / "index.jsonl").open("w", encoding="utf-8")
    counter = {"n": 0}

    with sync_playwright() as p:
        device_name = next((d for d in PREFERRED_DEVICES if d in p.devices), None)
        if not device_name:
            sys.exit("No iPhone profile found in this Playwright version")
        device = p.devices[device_name]
        manifest["profile"] = {"device": device_name, "user_agent": device["user_agent"],
                               "engine": "webkit", "locale": "fr-FR", "timezone": "Africa/Casablanca"}

        browser = p.webkit.launch(headless=not args.headed)
        context = browser.new_context(
            **device,
            locale="fr-FR",
            timezone_id="Africa/Casablanca",
            record_har_path=str(out / "page.har"),
            record_har_content="embed",
        )
        context.add_init_script(HOOK_JS)
        page = context.new_page()

        def on_websocket(ws):
            def log(direction, payload):
                entry = {"t": utc_now(), "url": ws.url, "dir": direction}
                if isinstance(payload, (bytes, bytearray)):
                    entry["hex"] = bytes(payload).hex()
                else:
                    entry["text"] = payload
                ws_log.write(json.dumps(entry, ensure_ascii=False) + "\n")
                ws_log.flush()

            ws_log.write(json.dumps({"t": utc_now(), "url": ws.url, "event": "open"}) + "\n")
            ws.on("framesent", lambda payload: log("sent", payload))
            ws.on("framereceived", lambda payload: log("recv", payload))
            ws.on("close", lambda _ws: ws_log.write(
                json.dumps({"t": utc_now(), "url": ws.url, "event": "close"}) + "\n"))

        def on_response(resp):
            counter["n"] += 1
            idx = counter["n"]
            rec = {"t": utc_now(), "i": idx, "status": resp.status, "method": resp.request.method,
                   "url": resp.url, "headers": resp.headers}
            try:
                body = resp.body()
                fname = safe_name(resp.url, idx)
                (out / "responses" / fname).write_bytes(body)
                rec["file"] = fname
                rec["sha256"] = hashlib.sha256(body).hexdigest()
                rec["size"] = len(body)
            except Exception as e:  # redirects and some responses have no body
                rec["body_error"] = e.__class__.__name__
            resp_index.write(json.dumps(rec, ensure_ascii=False) + "\n")
            resp_index.flush()

        def on_console(msg):
            console_log.write(json.dumps({"t": utc_now(), "type": msg.type, "text": msg.text},
                                         ensure_ascii=False) + "\n")
            console_log.flush()

        page.on("websocket", on_websocket)
        page.on("response", on_response)
        page.on("console", on_console)

        try:
            page.goto(args.url, wait_until="domcontentloaded", timeout=60_000)
        except Exception as e:  # noqa: BLE001
            manifest["goto_error"] = str(e)

        # Proof-of-work, WebSocket handshake, session_ready and page push all happen on their own.
        time.sleep(args.wait)

        try:
            (out / "dom.html").write_text(page.content(), encoding="utf-8")
            page.screenshot(path=str(out / "screenshot.png"), full_page=True)
            globals_ = page.evaluate(
                "() => Object.fromEntries(Object.keys(window)"
                ".filter(k => k.startsWith('__') && typeof window[k] !== 'function')"
                ".map(k => { try { return [k, JSON.parse(JSON.stringify(window[k]))]; }"
                " catch (e) { return [k, String(window[k])]; } }))"
            )
            (out / "globals.json").write_text(json.dumps(globals_, indent=2, ensure_ascii=False),
                                              encoding="utf-8")
            scripts = page.evaluate(
                "() => Array.from(document.querySelectorAll('script:not([src])')).map(s => s.textContent)"
            )
            for i, js in enumerate(scripts):
                (out / "inline_scripts" / f"inline_{i:02d}.js").write_text(js, encoding="utf-8")
            uid = page.evaluate("() => { try { return localStorage.getItem('_jy_uid'); } catch (e) { return null; } }")
            if uid:
                manifest["kit_session_id"] = uid
                manifest["kit_session_created_utc"] = decode_uid(uid)
            manifest["final_url"] = page.url
            manifest["title"] = page.title()
        except Exception as e:  # noqa: BLE001
            manifest["snapshot_error"] = str(e)

        context.close()  # writes the HAR
        browser.close()

    ws_log.close()
    console_log.close()
    resp_index.close()

    manifest["ws_message_types"] = extract_ws(out)
    manifest["ended_utc"] = utc_now()
    manifest["files"] = {str(f.relative_to(out)): sha256_file(f)
                         for f in sorted(out.rglob("*")) if f.is_file() and f.name != "manifest.json"}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    title = manifest.get("title") or ""
    got_page = any(k.endswith("page_content") for k in manifest["ws_message_types"])
    print(f"[+] Saved to {out}/  ({len(manifest['files'])} files)")
    print(f"[+] Title: {title!r}")
    print(f"[+] WebSocket messages: {manifest['ws_message_types'] or 'none'}")
    if "Modern Living" in title:
        print("[!] Decoy served: this request was not seen as a Moroccan phone")
    elif got_page:
        print("[+] Kit page received over WebSocket: see ws_extracted/")
    else:
        print("[!] No page_content received: check console.jsonl for [Bootstrap] errors")


if __name__ == "__main__":
    main()
