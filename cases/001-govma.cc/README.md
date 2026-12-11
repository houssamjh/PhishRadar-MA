# Case 001 · govma.cc: a smishing kit that hides from everyone but Moroccan phones

*Part of [PhishRadar-MA](../../README.md).*

Technical case study, evidence and indicators for a phishing-as-a-service campaign that impersonates the Moroccan
Ministry of Justice (fake traffic fines) and, on the same infrastructure, Visa, Banco Popular, Tigo and Apple in
Costa Rica, El Salvador and Guatemala. The kit names itself **Jieyou** in its template folder (`JIEYOUTEMPLATE-…`),
the name of a Chinese-language phishing service Google described in November 2026 ([GTIG](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold)).

**TLP:CLEAR** · investigation 27 Nov to 3 Dec 2026 · published 12 Dec 2026 · Yassir Sbai Fahim, Houssam Jihaz

![Cloaking flow](docs/figures/fig13_cloaking_flow.png)

## Key findings

| | |
|---|---|
| Lure | French SMS from a Moroccan mobile number (+212 7X XX XX XX, masked), link `https://govma.cc`, same fake 300 DH fine for every visitor |
| Cloaking | Geo filter (Morocco only) → client filter (curl 403) → phone User-Agent or a decoy blog → kit paths only → SHA-256 proof-of-work → page delivered over a WebSocket, whose upgrade re-checks the User-Agent |
| Data theft | Every keystroke on the card form is encrypted (AES-256-GCM + RSA-OAEP) and streamed live; the last step waits for an operator who can push OTP, voice OTP, DTMF or QR prompts |
| Infrastructure | 94.183.182.143 (AS56971, leased space) + two Tencent Cloud servers; **31 domains** run by the same operator since 7 Sep 2026; 6 more behind Cloudflare; 41 same-kit domains on separate infrastructure |
| Attribution | Jieyou, a Chinese-language phishing-as-a-service kit, used by a financially motivated operator. No sign of a state actor |

## Repository map

| Path                                                                                               | What it holds                                                                                                                             |
| -------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| [`docs/CASE_STUDY.md`](docs/CASE_STUDY.md)                                                         | The full write-up, every claim linked to a figure or a capture                                                                            |
| [`docs/KIT_INTERNALS.md`](docs/KIT_INTERNALS.md)                                                   | WebSocket protocol, proof-of-work, encryption, operator instructions, code excerpts, comparison with JWR                                  |
| [`docs/METHODOLOGY_AND_ETHICS.md`](docs/METHODOLOGY_AND_ETHICS.md)                                 | What we did, what is published or withheld, samples policy, TLP                                                                           |
| [`docs/DIAGRAMS.md`](docs/DIAGRAMS.md)                                                             | Mermaid sources of the diagrams                                                                                                           |
| [`docs/figures/`](docs/figures)                                                                    | 31 figures: screenshots (analyst workstation details blacked out), evidence cards built from the captures, diagrams                       |
| [`evidence/http/`](evidence/http/INDEX.md)                                                         | 55 request/response transcripts (27 Nov and 2 Dec), headers verbatim                                                                      |
| [`evidence/websocket/`](evidence/websocket/ws_transcript_2026-12-02.md)                            | All 66 WebSocket frames of a session, control frames verbatim                                                                             |
| [`evidence/decoys/`](evidence/decoys)                                                              | The decoy blog served to desktop browsers, complete                                                                                       |
| [`evidence/session_timeline_2026-11-27_caido.csv`](evidence/session_timeline_2026-11-27_caido.csv) | 35-request timeline of the first full run                                                                                                 |
| [`ioa/`](ioa)                                                                                      | Indicators of attack (behaviours that survive domain rotation), hunting queries, MITRE ATT&CK mapping                                     |
| [`iocs/`](iocs)                                                                                    | Domains (block / review), IPs, URLs, network IOC table, file hashes, TLS certificates, SSH host keys, STIX 2.1 bundle                     |
| [`detection/`](detection)                                                                          | YARA, Sigma (proxy), Suricata (HTTP, DNS, TLS SNI)                                                                                        |
| [`hunting/hunting_queries.md`](hunting/hunting_queries.md)                                         | urlscan, CT, Shodan, FOFA, Censys pivots, incl. favicon hash and decoy titles                                                             |
| [`infrastructure/`](infrastructure)                                                                | RIPE / APNIC / RDAP records, DNS, urlscan results, domains by tier, hunt notes, attribution                                               |
| [`tools/`](tools)                                                                                  | Three scripts to reproduce the analysis: capture with crypto hooks, WebSocket extraction from a HAR, decoding of the kit's on-canvas text |

## What is published and what is not

Published: everything a defender or researcher needs to **detect, hunt and reproduce our observations**: every request
and response header, every API reply, the WebSocket control frames, the cloaking responses, the decoy pages, hashes of
every kit file, code excerpts, and the infrastructure records.

Not published: the kit's page templates (the fake Ministry pages and card form, HTML/CSS), the 297 KB kit runtime and
the step scripts. They are replaced by SHA-256 hashes everywhere. A clean copy of a government payment page is a
ready-made phishing asset. **CERTs and vetted researchers can request the samples**: iduzzel@protonmail.com.

## Method and ethics

Passive lookups (DNS, RDAP, Certificate Transparency, urlscan, OTX passive DNS, Shodan) and controlled interaction
from a Moroccan connection with test data only. No real card data, no login attempt on the back-office, no exploitation.
Reported to DGSSI / maCERT on 7 December 2026 (TLP:AMBER, full report and evidence), before publication.

The SMS sender number is masked in this repository: the line may belong to someone whose SIM card or identity was
abused. The full number went to DGSSI / maCERT.

## Licence

See [LICENSE.md](../../LICENSE.md): text and figures CC BY 4.0, indicators and detection rules free to use, scripts MIT.
