# WebSocket protocol of the kit (govma.cc, observed 27 Nov and 2 Dec 2026)

Endpoint: `wss://govma.cc/ws/user?nonce=<32 hex>&userId=u_<id>&domain=govma.cc`
The nonce comes from the loader page (`window.__WS_NONCE__`) or from `GET /api/ws/reconnect-nonce?tpl=JIEYOUTEMPLATE-20261124215436-7C28&domain=govma.cc`.

Handshake gate: the server re-checks the User-Agent on the upgrade request. A desktop UA gets
`403 {"error":"device not allowed"}` even when the HTTP page was served (27 Nov records 5678-5685, 5727-5733).
Client hints (`sec-ch-ua-mobile`, `sec-ch-ua-platform`) are not checked.

## Message flow (one victim session)
| # | Direction | type | Payload / role |
|---|---|---|---|
| 1 | server -> client | `identity` | `{userId}`. Returning visitors are re-linked to their earlier customer id |
| 2 | server -> client | `ws_challenge` | `{seed, difficulty:3}`: proof of work |
| 3 | client -> server | `ws_challenge_response` | `{nonce}`: hex counter so that SHA-256(seed+nonce) starts with 3 zero hex digits |
| 4 | server -> client | `session_ready` | `{preloadCss}` |
| 5 | client -> server | `asset_request` | `{assets:["_common_css","_common_js"]}` |
| 6 | server -> client | `asset_content` | `_loader_js` (main kit runtime, 296,816 B) |
| 7 | server -> client | `page_content` | `{html, css, js, meta}` for the current page |
| 8 | client -> server | `page_request` | `{page:"Ticket-s3fs3f5"}`, then `Payment-sf5s6df` |
| 9 | client -> server | `customer_sync` | encrypted `{key, iv, data}`: field values streamed while the victim types (`data-jy-sync="true"`) |
| 10 | server -> client | `submit_ack` | `{submitId, message}` |
| 11 | server -> client | `instruct` | operator command: show OTP / voice OTP / DTMF / QR code / phone / card field, with `vars` |
| 12 | client -> server | `instruct_ack` | encrypted |
| - | both | `ping` / `pong` | keep-alive |
| - | server -> client | `kick`, `access_denied` | session terminated / visitor blocked |
| - | server -> client | `error` | `40001` decryption failed -> page reload; `40002` verification failed; `40003` request failed; `40004` page not found; `40005` access denied |

Encrypted message types (from the loader): `customer_sync`, `card_submit`, `login_submit`, `await_instruct`, `instruct_ack`.

## Encryption
`GET /api/crypto/key?customerId=u_...` returns an RSA-2048 SPKI key bound to the customer id (same key on
15:01 and 15:26 on 27 Nov). For each message the client draws an AES-256-GCM key and a 12-byte IV, encrypts
the JSON with AES-GCM and wraps the AES key with RSA-OAEP-SHA256. Body: `{customerId, key, iv, data}`.
Only the server can decrypt. To see plaintext in a lab, hook `__jyAesGcmEncrypt` / `__jyRsaOaepEncrypt`
or `crypto.subtle.encrypt` in the browser (see tools/capture_kit.py).

## HTTP side channel
`POST /api/customer/submit` (encrypted body) returns `{"code":0,"data":{"buttonType":"submit"|"await_instruct","submitId":...}}`.
`GET /api/customer/com-pending?customerId=...` is polled for pending operator instructions.
