# Infrastructure notes - 94.183.182.143 and the sister domains

All lookups 2026-12-03 unless stated. Raw outputs sit next to this file.

## Hosting chain
* `94.183.182.143`, route `94.183.182.0/24`, origin **AS56971** ("AS56971 Cloud"), netname **CloudBackbone**, RIPE country **US**.
* LIR: **CGI GLOBAL LIMITED**, Hong Kong (ORG-CGL23-RIPE). The inetnum is maintained by **Gold IP L.L.C-FZ** (UAE IP broker), whose
  remark says it only administers the address space; BGP, hosting and transit are run by the downstream customer.
* NOC role: **CloudBackbone NOC, Laevastiku 3r, 10313 Tallinn, Estonia**, `noc@cloudbackbone.net`, abuse `abuse@cloudbackbone.net`.
* Leased space: route object created 2025-10-07, inetnum created 2025-10-15, last modified 2026-11-10.
* No reverse DNS. Shodan geolocates the IP to Shiraz, Iran (docs/figures/fig20). That comes from the history of the 94.183.0.0/16 block,
  not from the current operator: RIPE says US, the LIR is in Hong Kong and the NOC in Estonia. It is **not** an attribution signal.
* Geofeed declared at https://as56971.net/geofeed.csv (download only, not retrieved here).

## Domains
14 domains, all on `share-dns` name servers (numbered pairs A1-A12 / B1-B12 .share-dns.com/.net), 12 resolving today to
94.183.182.143. `apple-gt.com` is on **clientHold** since 2026-11-30 (NXDOMAIN). `visacsv.cc`, the oldest Visa domain
(2026-09-17) and the one flagged by Gridinsoft, now points to **43.164.197.64** (APNIC: ACEVILLE PTE LTD, Singapore; block registered for Brazil).

Registrars used: Gname (govma.cc, visaucr.cc), Dynadot (6 Visa .cc), GMO Onamae (3 Visa .com), Rumahweb Indonesia
(apple-gt.com, visaorcr.com), Realtime Register (bpopulaocr.com). Five registrars for 14 domains spreads the takedown effort.

## Timeline (UTC)
| Date | Event |
|---|---|
| 2026-09-17 | visacsv.cc registered (Dynadot) - first domain of the cluster |
| 2026-09-18 -> 09-27 | visasvc.cc, visavcr.cc, visaocr.cc (wildcard cert), visaicr.cc |
| 2026-10-14 | visasvx.cc |
| 2026-10-19 15:04-15:10 | New Let's Encrypt certs for visasvx, visasvc, visavcr, visaocr, visaicr .cc **and** visaicr.com within 6 minutes: scripted re-issue, most likely a move to a new server |
| 2026-10-26 | bpopulaocr.com (Banco Popular) |
| 2026-11-05 | apple-gt.com, visaorcr.com; first public urlscan hits arrive through the shortener **ln.run** |
| 2026-11-10 | urlscan captures visasvx.cc live: Spanish Visa "Consulta tus Puntos" page asking for a phone number |
| 2026-11-16 | visabcr.com |
| 2026-11-26 14:52:30 | **govma.cc registered (Gname)**; its certificate was logged in CT at 14:55:49, three minutes later (notBefore 13:57:19 is back-dated by Let's Encrypt) |
| 2026-11-27 | SMS lure received, investigation starts, full 3-step test session 15:00-15:28 |
| 2026-11-29 | visadcr.com |
| 2026-11-30 | apple-gt.com put on clientHold by its registrar |
| 2026-12-01 | visaucr.cc (Gname); delivered through ln.run/ixxzz the same evening |

## Delivery
* SMS from a Moroccan mobile number (**+212 7X XX XX XX**, masked; full number shared with DGSSI / maCERT) with the bare link `https://govma.cc` (docs/figures/fig01).
* For the Visa cluster, public scans were submitted from **ln.run** short links (xxXEI, u3bst, laYgj, ixxzz), which suggests SMS with shortened links.

## Neighbourhood
See the report: other addresses in 94.183.182.0/24 have their own abuse history. Same leased /24, no proven link to this operator.
