import json, sys, base64, os, collections, hashlib
har = json.load(open(sys.argv[1], encoding='utf-8')); out = sys.argv[2]
os.makedirs(out, exist_ok=True)
ents = har['log']['entries']
# 1) WebSocket messages
ws = ents[1]['_webSocketMessages']
types = []
with open(os.path.join(out, 'ws_messages.jsonl'), 'w', encoding='utf-8') as f:
    for k, m in enumerate(ws):
        d = m.get('data', '')
        try:
            j = json.loads(d); t = j.get('type'); p = j.get('payload')
        except Exception:
            j, t, p = None, '(non-json)', None
        types.append((k, m['type'], m.get('time'), t, len(d)))
        f.write(json.dumps({'i': k, 'dir': m['type'], 'time': m.get('time'), 'len': len(d), 'data': d}, ensure_ascii=False) + '\n')
        if t == 'page_content' and isinstance(p, dict):
            for fld, ext in (('html','html'),('css','css'),('js','js')):
                if p.get(fld): open(os.path.join(out, f'ws{k:02d}_page_content.{ext}'), 'w', encoding='utf-8').write(p[fld])
            meta = {kk: vv for kk, vv in p.items() if kk not in ('html','css','js')}
            open(os.path.join(out, f'ws{k:02d}_page_content.meta.json'), 'w', encoding='utf-8').write(json.dumps(meta, indent=1, ensure_ascii=False))
        if t == 'asset_content' and isinstance(p, dict):
            for name, a in p.items():
                if isinstance(a, dict):
                    for fld in ('css','js'):
                        if a.get(fld): open(os.path.join(out, f'ws{k:02d}_{name}.{fld}'), 'w', encoding='utf-8').write(a[fld])
for k, d, t, typ, ln in types:
    print(f"{k:3} {d:7} {t:.3f} {typ:28} {ln}")
# 2) govma.cc HTTP bodies
for i, e in enumerate(ents):
    url = e['request']['url']
    if 'govma.cc' not in url or e['response']['status'] == 101: continue
    c = e['response'].get('content', {})
    txt = c.get('text')
    if txt is None: continue
    raw = base64.b64decode(txt) if c.get('encoding') == 'base64' else txt.encode('utf-8')
    name = f"http{i:02d}_" + (url.split('?')[0].rstrip('/').split('/')[-1] or 'root')
    open(os.path.join(out, name), 'wb').write(raw)
    print("saved", name, len(raw), hashlib.sha256(raw).hexdigest()[:16])
# geojs response (third-party, victim-side geo lookup)
for i, e in enumerate(ents):
    if 'geojs.io' in e['request']['url']:
        print("geojs request headers:", {h['name']: h['value'] for h in e['request']['headers'] if h['name'].lower() in ('referer','origin')})
