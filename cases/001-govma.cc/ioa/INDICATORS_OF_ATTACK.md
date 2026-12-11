# Indicators of attack (IOA)

Domains and IPs in [`../iocs/`](../iocs) will rotate. The behaviours below are how the kit works, so they keep matching
on new domains. Each one is backed by a capture in [`../evidence/`](../evidence) or by the runtime code
([`../docs/KIT_INTERNALS.md`](../docs/KIT_INTERNALS.md)). ATT&CK mapping: [`mitre_attack_mapping.csv`](mitre_attack_mapping.csv).

| ID | Behaviour | Where to see it | Observed / from code |
|---|---|---|---|
| IOA-01 | SMS from a local mobile number with a bare link to a newly registered `.cc` / `.com` domain that reads like a government or bank name (`govma`, `visa…cr`, `tigosv`) | SMS filtering, user reports | Observed |
| IOA-02 | Same URL answers differently by client: 403 outside the target country, 403 to curl, a lifestyle blog to desktop browsers and scanners, a 51 KB spinner page to phones | Proxy logs (status / size per User-Agent), active checks | Observed |
| IOA-03 | Page body holds `window.__WS_NONCE__`, `window.__WS_POW_SEED__`, `window.__WS_POW_DIFF__` and `window.__OFFICIAL_WEBSITE__` pointing to a real government or bank site | Proxy with TLS inspection, sandbox, YARA | Observed |
| IOA-04 | WebSocket upgrade to `/ws/user?nonce=<32 hex>&userId=u_<18 chars>` right after the page load; refused `403 {"error":"device not allowed"}` when the upgrade carries a desktop User-Agent | Proxy / IDS | Observed |
| IOA-05 | Proof-of-work inside the WebSocket (`ws_challenge` → `ws_challenge_response`) before any content | Browser / sandbox WebSocket logs | Observed |
| IOA-06 | Within seconds of the visit, the browser calls two or more of: `get.geojs.io`, `ipwho.is`, `ipinfo.io`, `api.ip.sb`, `ipapi.co`, `freeipapi.com`, `ip-api.com`, `geolocation-db.com` | Proxy / DNS logs | From code (list in the runtime) |
| IOA-07 | `GET /api/crypto/key?customerId=u_…` then a stream of small WebSocket frames shaped `{"type":"customer_sync","payload":{"key","iv","data"}}` while the user types | Proxy with TLS inspection, browser logs | Observed (45 frames on the card page) |
| IOA-08 | After a form submit answered `buttonType: await_instruct`, the page polls `/api/customer/com-pending?customerId=u_…` and waits | Proxy | Observed |
| IOA-09 | Shortly after a card payment attempt, the cardholder is asked for an SMS code, a voice code, DTMF digits or a QR scan they did not start | Bank fraud monitoring, customer complaints | From code (operator steps not observed) |
| IOA-10 | After the operator approves, the victim is redirected to the real site named in `__OFFICIAL_WEBSITE__` (5 s delay) | Browser history, proxy (phishing domain followed by the official domain) | From code |
| IOA-11 | Fake `Index of` listings (`database_backup.sql`, `admin_passwords.txt`, `deploy_key.pem`) under `/api/proxy/`, with a different `Server` banner and new dates on every load; no path ever returns 404 | Active scanning, proxy | Observed |
| IOA-12 | A Go JSON API on TCP/8800 of the same host, `{"code":10002,"message":"请求未携带token，无权限访问"}` without a token, CORS `*` with `X-Shopify-Session` allowed | Internet scanning (Shodan, Censys), active checks | Observed |
| IOA-13 | Several lookalike domains on the same `share-dns` name servers getting Let's Encrypt certificates within minutes of each other (7 in 6 minutes on 19 Oct 2026) | Certificate Transparency monitoring | Observed (CT) |
| IOA-14 | Decoy pages titled `Modern Living — Slow ideas for a faster world`, `Studio Works`, `Dev Notes`, with `noindex, nofollow`, gradient covers and letter avatars | urlscan, search engines | Observed |

## Hunting queries for proxy logs

Splunk (field names vary by proxy):

```
index=proxy (url="*/ws/user?nonce=*&userId=u_*" OR url="*/api/customer/com-pending?customerId=u_*"
  OR url="*/api/crypto/key?customerId=u_*" OR url="*/templates/JIEYOUTEMPLATE-*" OR url="*/api/ws/reconnect-nonce?tpl=*")
| stats count min(_time) as first max(_time) as last values(url) as urls by src_ip dest_host
```

```
index=proxy dest_host IN ("get.geojs.io","ipwho.is","ipinfo.io","api.ip.sb","ipapi.co","freeipapi.com","ip-api.com","geolocation-db.com")
| bin _time span=30s
| stats dc(dest_host) as geo_apis values(dest_host) as apis by _time src_ip
| where geo_apis >= 2
```

Microsoft Sentinel (CommonSecurityLog):

```
CommonSecurityLog
| where RequestURL has_any ("/ws/user?nonce=", "/api/customer/com-pending?customerId=u_",
    "/api/crypto/key?customerId=u_", "/templates/JIEYOUTEMPLATE-", "/api/ws/reconnect-nonce?tpl=")
| summarize hits = count(), first = min(TimeGenerated), last = max(TimeGenerated), urls = make_set(RequestURL, 20)
    by SourceIP, DestinationHostName
```

The geolocation query alone is noisy (legitimate sites use these services). Use it to rank, together with the age of the
domain visited just before.

## For banks and card issuers

- Card-not-present attempts within minutes of an SMS wave, followed by an OTP entered from the cardholder's phone.
- Complaints mentioning a 300 DH traffic fine, PV 18472639-RF-2024 or "A. Benali" come from this kit's Moroccan template.
