# govma.cc: anatomy of a smishing kit that only shows itself to Moroccan phones

*Technical case study · TLP:CLEAR · published 12 December 2026 · Yassir Sbai Fahim, Houssam Jihaz · [PhishRadar-MA](../../../README.md)*

Every claim below points to a figure in [`figures/`](figures) or to a capture in [`../evidence/`](../evidence).

## TL;DR

- An SMS impersonating the Ministry of Justice (unpaid traffic fine) links to `govma.cc`, registered on 26 Nov 2026.
- The site serves its phishing pages only to a Moroccan IP with a phone User-Agent, on paths the kit knows, after a
  SHA-256 proof-of-work, and only over a WebSocket whose upgrade checks the User-Agent a second time. Everyone else
  gets a 403, a generated lifestyle blog, or an endless spinner.
- Every keystroke on the card form is encrypted in the browser and streamed live. The card step then waits for an
  operator who can push OTP, voice-OTP, DTMF or QR prompts.
- The server is shared: 17 domains have pointed to 94.183.182.143, and two Tencent Cloud servers carry 14 more. In
  total 31 domains run by the same operator since 7 Sep 2026, against Visa, Banco Popular, Tigo and Apple in Costa Rica,
  El Salvador and Guatemala before Morocco.
- The kit names itself in its own code: template folder `JIEYOUTEMPLATE-…`, `jy` prefixes everywhere, Chinese page notes.
  **Jieyou** is a Chinese-language phishing-as-a-service platform named by Google in November 2026 ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold));
  Google published no indicators, so the link is a name match.

## 1. The lure

![SMS lure](figures/fig01_sms_lure.png)

> Vous avez une amende routière en souffrance. Veuillez regler le montant du via la page de paiement officielle
> indiquee dans le present avis. https://govma.cc

Sent from a Moroccan mobile number (**+212 7X XX XX XX**; the full number went to DGSSI / maCERT only, since the line may belong to
someone whose SIM or identity was abused), with a bare link and no tracking token. The domain reads
like `gov` + `ma` on the `.cc` TLD. The Ministry of Justice and DGSSI have warned about fake traffic-fine sites and SMS
waves during 2026 ([SNRT News](https://snrtnews.com/fr/article/le-ministere-de-la-justice-met-en-garde-contre-un-site-frauduleux-de-paiement-des-amendes),
[Le360](https://fr.le360.ma/societe/fausses-amendes-routieres-la-dgssi-alerte-sur-une-campagne-de-sms-frauduleux_2SYO73L7PRCI3ADTVG333SUQQI/)).

## 2. Five layers of cloaking

![Cloaking flow](figures/fig13_cloaking_flow.png)

![Cloaking matrix](figures/fig23_cloaking_matrix.png)

| Request | Result | Proof |
|---|---|---|
| From outside Morocco (VPN exit in Paris) | `403` "Service not available in your region" | [fig02](figures/fig02_geo_block_vpn_403.png) |
| From Morocco with `curl`'s default User-Agent | the same 403 page | [fig03](figures/fig03_curl_403_vs_iphone_loader.png), [transcript](../evidence/http/from_screenshots/geo_block_403.http) |
| From Morocco, `curl` with an iPhone User-Agent | the loader page (spinner, nonce, PoW seed) | [fig03](figures/fig03_curl_403_vs_iphone_loader.png) |
| Desktop browser, or nmap's User-Agent | a generated decoy blog, "Modern Living" (15,066 bytes) | [fig04](figures/fig04_decoy_modern_living.png), [full page](../evidence/decoys/decoy_Modern_Living_govma.cc.html.txt) |
| Phone User-Agent, unknown path | HTTP 200, never a 404: content discovery "finds" every candidate file | [fig11d](figures/fig11d_tarpit_every_path_200.png) |
| `https://94.183.182.143/` | a second decoy, "Dev Notes" | [fig05](figures/fig05_decoy_dev_notes_bare_ip.png) |
| Phone UA on the page, desktop UA on the WebSocket upgrade | page served, then `403 {"error":"device not allowed"}` ×8 | [fig06](figures/fig06_ws_device_not_allowed.png), [transcripts](../evidence/http/INDEX.md) |
| Any path under `/api/proxy/` | fake "Index of" pages listing `database_backup.sql`, `admin_passwords.txt`, `deploy_key.pem`, `config.php.bak`, with a different server banner (IIS 8.5, Apache 2.2.34, OpenResty, nginx) and new dates on each load | [fig11a](figures/fig11a_honeypot_listing_iis.png), [fig11b](figures/fig11b_honeypot_listing_apache.png), [fig11c](figures/fig11c_honeypot_listing_nginx.png) |

Two details matter for anyone trying to reproduce it:

- **Client hints are ignored.** Requests that claimed Android in the User-Agent but sent `sec-ch-ua-mobile: ?0` and
  platform "Windows" still got the loader (records 5676 and 5725).
- **The WebSocket upgrade is checked separately.** A UA-switcher extension rewrites only the page request, so the
  upgrade leaks the real desktop User-Agent and is refused. DevTools device emulation, or a real phone, passes.

![WebSocket device check](figures/fig06_ws_device_not_allowed.png)

The decoy pages look generated: gradient covers instead of photos, letter avatars, a newsletter form that does nothing,
`noindex, nofollow`. The same decoy titles ("Modern Living", "Studio Works", "Dev Notes") appear on other sites that
run the kit, which makes them a usable hunting pivot ([hunting queries](../hunting/hunting_queries.md)).

## 3. The page never exists over HTTP

![Protocol sequence](figures/fig14_protocol_sequence.png)

The HTTP response is a 51 KB loader: a spinner, an obfuscated bootstrap and these variables
([transcript](../evidence/http/2026-11-27/5676_GET_root_200.http)):

```js
window.__WS_NONCE__ = "75990e1d60a40c5d02a2aaa82acfde83";
window.__TPL__ = "JIEYOUTEMPLATE-20261124215436-7C28";
window.__OFFICIAL_WEBSITE__ = "https://amendes.justice.gov.ma/";
window.__WS_POW_SEED__ = "29893c33bdf9e38ce7581c3358acd8bf";
window.__WS_POW_DIFF__ = 3;
```

The browser then opens `wss://govma.cc/ws/user?nonce=…&userId=u_…`, solves a proof-of-work and only then receives
the kit runtime and the page itself:

![Proof-of-work handshake](figures/fig07_pow_handshake.png)

The three pages arrive as `page_content` messages named `Inquiry-wsd6f555`, `Ticket-s3fs3f5` and `Payment-sf5s6df`,
with Chinese notes from the operator's page builder: 首页 (home), 罚单页 (fine page), 填卡页 (card page)
([transcript](../evidence/websocket/ws_transcript_2026-12-02.md)).

| Plate | Fake fine | Card form |
|---|---|---|
| ![home](figures/fig08a_kit_home_plate.png) | ![fine](figures/fig08b_kit_fake_fine.png) | ![card](figures/fig08c_kit_card_form.png) |

Every visitor gets the same fine: PV 18472639-RF-2024, owner "A. Benali", RN9 Casablanca, 72 km/h in a 60 zone,
300 DH, dated 15 days before the visit. Whatever plate is typed in.

## 4. Live keystrokes and an operator in the loop

![Keystroke stream](figures/fig09_keystroke_stream.png)

- `GET /api/crypto/key?customerId=u_…` returns an RSA-2048 key bound to the visitor's id: the same key 25 minutes
  apart ([5688](../evidence/http/2026-11-27/5688_crypto_key_200.http), [5736](../evidence/http/2026-11-27/5736_crypto_key_200.http)).
- Each `customer_sync` frame carries a fresh AES-256-GCM key wrapped with RSA-OAEP-SHA256. Only the server can decrypt.
  45 such frames were sent while test data was typed on the card page, before any button was pressed.
- The sync also carries device, language, time zone, `document.cookie` and an IP geolocation pulled from a list of eight
  public services.
- The card step's submit is answered `buttonType: await_instruct`; the page then polls
  `/api/customer/com-pending` and listens for `instruct` messages: `otp`, `voice_otp`, `dtmf`, `qrcode`.

![Operator instructions](figures/fig10_operator_instruct.png)

No operator answered our test sessions, so what happens next was not observed: the list above is what the code
supports. Once the operator approves, the runtime sends the victim to the real `amendes.justice.gov.ma` five seconds
later, so the visit ends on the genuine site.

The same live-relay model is documented for other Chinese-language kits. Group-IB's JWR kit (Smishing Triad ecosystem)
gives its WebSocket channel to a dedicated Web Worker with an HTTP long-poll fallback and binds 32 operator commands
([Group-IB](https://www.group-ib.com/blog/smishing-triad-outsider-jwr/)); Google describes Chinese-language services
moving to real-time interception of OTP codes ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/chinese-language-phishing-services)).
The govma.cc kit is a different code base: it wraps every message with RSA-OAEP where JWR sends its AES key in clear.

More detail and code excerpts: [`KIT_INTERNALS.md`](KIT_INTERNALS.md).

## 5. The back office on TCP/8800

A Go HTTP API on port 8800 answers with Chinese error messages and requires a token
([transcript](../evidence/http/from_screenshots/port8800_responses.http)):

```json
{"code":10002,"message":"请求未携带token，无权限访问","error":"error some","originUrl":"/user/detail"}
```

("request carries no token, no permission"). No login was attempted.

![port 8800](figures/fig12b_port8800_user_detail.png)

## 6. Not one site: a cluster

![Cluster map](figures/fig15_cluster_map.png)

| Server | Owner | Domains |
|---|---|---|
| 94.183.182.143 | CloudBackbone / CGI Global, AS56971 (leased space, RIPE country US) | 17 seen, 13 live on 3 Dec: govma.cc, 11 Visa, 3 Banco Popular, tigosv.cc, apple-gt.com |
| 43.172.64.235 | Tencent Cloud | 10 Visa / Banco Popular Costa Rica domains, incl. the oldest, `visasslcr.cc` (7 Sep) |
| 43.164.197.64 | Tencent Cloud | visacsv.cc, visacsi.cc, visaciro.gu.cc |

What ties them together:

- the same `share-dns` name-server family on all 31 domains, whatever the registrar (Gname, Dynadot, GMO, Rumahweb,
  Realtime Register);
- seven Let's Encrypt certificates issued within six minutes on 19 Oct, the Tigo El Salvador domain included:

![Certificate batch](figures/fig17_cert_batch_19oct.png)

- the ln.run shortener in front of four Visa domains, and the same Spanish Visa page ("Consulta tus Puntos") seen on
  two of them.

Morocco came late:

![Registration timeline](figures/fig16_registration_timeline.png)

The govma.cc certificate was logged in Certificate Transparency at 14:55:49 UTC, three minutes after the domain was
registered (14:52:30). The SMS screenshot reads "today, 23:11": if that was 26 November, the first messages went out
about eight hours later.

Six more domains sit behind Cloudflare and are linked by the ln.run links, the identical Visa page or a shared
Cloudflare account (tier 2). Another 41 use the same kit against Costa Rica, El Salvador and Argentina on separate
infrastructure (tier 3: maybe another customer of the same service). Full list and method:
[`infrastructure/HUNT_2026-12-03.md`](../infrastructure/HUNT_2026-12-03.md).

Hosting notes: the /24 is leased address space (administered by a UAE broker, LIR in Hong Kong, network operations
contact in Tallinn). GeoIP databases place it in Shiraz, Iran: that is the block's history, not the operator.

![Shodan host view](figures/fig20_shodan_host.png)

## 7. Who is behind it

| Indicator | Points to | Weight |
|---|---|---|
| Chinese error messages on :8800, Chinese page notes 首页 / 罚单页 / 填卡页, Chinese CSS comments | Chinese-speaking developers | strong |
| `JIEYOUTEMPLATE-…`, `jy` prefix on functions, attributes and storage keys | Jieyou, the Chinese-language PhaaS platform Google described on 16 Nov 2026 (it added an LLM chatbot for its customers in June). Name match only: no public IOCs to compare. Markers differ from other documented kits such as JWR ([KIT_INTERNALS §10](KIT_INTERNALS.md#10-compared-with-a-documented-kit-jwr)) | strong for the kit family |
| Live operator channel, OTP / voice / DTMF / QR prompts | real-time OTP relay, as in other Chinese-language kits | medium |
| One server, 31 domains, 4 countries, one certificate script | one operator, financially motivated | high for shared infrastructure, moderate for a single operator |
| Leased hosting, cheap TLDs, five registrars | commodity cybercrime | weak alone |

No evidence points to a state actor: the goal is card data and live OTPs. The kit developer and the person sending the
SMS are probably different people.

For scale: Google sued the operators of the "Lighthouse" kit in November 2025, citing more than one million victims in
over 120 countries; the 194,000-domain figure often quoted alongside it comes from Palo Alto Networks' reporting on
Smishing Triad, not from Google ([SecurityWeek](https://www.securityweek.com/google-sues-chinese-cybercriminals-behind-lighthouse-phishing-kit/)).
Silent Push tracks the wider Smishing Triad ecosystem in at least 121 countries
([Silent Push](https://www.silentpush.com/blog/smishing-triad)). We do not claim govma.cc belongs to either.

## 8. Detection and blocking

- Behaviours that survive domain rotation (14 indicators of attack, hunting queries, ATT&CK mapping): [`ioa/`](../ioa).
- Block: [`iocs/domains_block_tier1_tier2.txt`](../iocs/domains_block_tier1_tier2.txt), [`iocs/ips_block.txt`](../iocs/ips_block.txt).
- Review before blocking at scale: `iocs/*_review_tier3.txt`.
- Proxy / IDS: [`detection/`](../detection) (paths `/templates/JIEYOUTEMPLATE-`, `/ws/user?nonce=`, `/api/customer/com-pending?customerId=u_`, the loader's `window.__WS_POW_SEED__`).
- File hashes stable across 27 Nov and 2 Dec: the three step scripts, `BaseBrowserChanges.js`, the favicon ([`iocs/file_hashes.csv`](../iocs/file_hashes.csv)).
- To reproduce safely: a Moroccan IP, a real phone or DevTools device emulation (not a UA-switcher), test data only.

## 9. Advice

- **Public:** a Moroccan traffic fine is paid on `amendes.justice.gov.ma`, never through an SMS link.
- **Banks and card issuers:** expect card-not-present attempts within minutes of a visit, with the victim relaying the
  OTP live. Complaints mentioning 300 DH or PV 18472639-RF-2024 point here.
- **Telecom operators:** the sender number and the `govma.cc`-style link pattern.

## Sources

- SNRT News, Ministry of Justice warning: <https://snrtnews.com/fr/article/le-ministere-de-la-justice-met-en-garde-contre-un-site-frauduleux-de-paiement-des-amendes>
- Le360, DGSSI alert: <https://fr.le360.ma/societe/fausses-amendes-routieres-la-dgssi-alerte-sur-une-campagne-de-sms-frauduleux_2SYO73L7PRCI3ADTVG333SUQQI/>
- Google GTIG, "GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold" (16 Nov 2026, names Jieyou): <https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold>
- Google GTIG, "2 PhaaS 2 Furious: The Evolution of Chinese-Language Phishing Services" (25 May 2026): <https://cloud.google.com/blog/topics/threat-intelligence/chinese-language-phishing-services>
- Group-IB, "Smish. Click. Drained: Inside the Smishing Triad's Phishing Cockpit" (14 Sep 2026): <https://www.group-ib.com/blog/smishing-triad-outsider-jwr/>
- Netcraft, Detecting Cloaking & Geofencing Evasion (12 Aug 2026): <https://www.netcraft.com/blog/detecting-cloaking-geofencing-evasion>
- Silent Push, Smishing Triad (10 Apr 2025): <https://www.silentpush.com/blog/smishing-triad>
- SecurityWeek, Google sues Lighthouse operators (12 Nov 2025): <https://www.securityweek.com/google-sues-chinese-cybercriminals-behind-lighthouse-phishing-kit/>
- Gridinsoft verdict on visacsv.cc: <https://gridinsoft.com/online-virus-scanner/url/visacsv-cc>
- Revista Summa, Costa Rica SMS fraud wave (May 2026): <https://revistasumma.com/?p=242007>
