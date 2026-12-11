# PhishRadar-MA

Open research on phishing and smishing campaigns that target people in Morocco. Each case comes with the evidence,
indicators and detection rules we produced, published only after the Moroccan authorities have been notified.

**TLP:CLEAR** · Yassir Sbai Fahim, Houssam Jihaz

## Cases

| # | Campaign | Lure | First seen | Disclosure |
|---|---|---|---|---|
| 001 | [govma.cc](cases/001-govma.cc/) | Fake traffic fine from the Ministry of Justice, paid by card | 26 Nov 2026 | Reported to DGSSI / maCERT on 7 Dec 2026, published 12 Dec 2026 |

## Case 001 at a glance

![Cloaking flow](cases/001-govma.cc/docs/figures/fig13_cloaking_flow.png)

- **Lure:** a French SMS from a Moroccan mobile number about an unpaid traffic fine, linking to `https://govma.cc`.
- **Cloaking:** the phishing page only shows to a Moroccan IP with a phone User-Agent. Everyone else gets a 403, a
  generated lifestyle blog or fake "admin_passwords.txt" listings. The page itself only arrives over a WebSocket, after a
  SHA-256 proof-of-work.
- **Theft:** every keystroke on the card form is encrypted (AES-256-GCM + RSA-OAEP) and streamed live, before the victim
  clicks "Payer". The last step waits for an operator who can ask for an SMS code, a voice code, DTMF digits or a QR scan.
- **Infrastructure:** 31 domains run by the same operator on three servers since 7 Sep 2026, also targeting Visa,
  Banco Popular, Tigo and Apple customers in Costa Rica, El Salvador and Guatemala.
- **Kit:** Jieyou, a Chinese-language phishing-as-a-service platform. No sign of a state actor.

Read the [case study](cases/001-govma.cc/docs/CASE_STUDY.md), the [kit internals](cases/001-govma.cc/docs/KIT_INTERNALS.md)
or start from the [case README](cases/001-govma.cc/README.md).

## For defenders

| Need                   | Where                                                                                                                                                                                                       |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Block                  | [37 domains](cases/001-govma.cc/iocs/domains_block_tier1_tier2.txt), [3 IPs](cases/001-govma.cc/iocs/ips_block.txt), [URLs](cases/001-govma.cc/iocs/urls_block.txt)                                         |
| Review before blocking | [41 same-kit domains](cases/001-govma.cc/iocs/domains_review_tier3.txt) on separate infrastructure                                                                                                          |
| Detect                 | [YARA, Sigma, Suricata](cases/001-govma.cc/detection/)                                                                                                                                                      |
| Hunt                   | [Indicators of attack](cases/001-govma.cc/ioa/INDICATORS_OF_ATTACK.md), [hunting queries](cases/001-govma.cc/hunting/hunting_queries.md), [ATT&CK mapping](cases/001-govma.cc/ioa/mitre_attack_mapping.csv) |
| Import                 | [STIX 2.1 bundle](cases/001-govma.cc/iocs/stix2.1_bundle.json), [network IOCs](cases/001-govma.cc/iocs/network_iocs.csv), [file hashes](cases/001-govma.cc/iocs/file_hashes.csv)                            |
| Reproduce              | [HTTP transcripts](cases/001-govma.cc/evidence/http/INDEX.md), [WebSocket frames](cases/001-govma.cc/evidence/websocket/ws_transcript_2026-12-02.md)                                                        |

## How we work

- **Authorities first.** DGSSI / maCERT receive the full report (TLP:AMBER) before anything is made public.
- **No harm.** Passive lookups and controlled interaction with test data only: no real card data, no login attempt, no
  exploitation.
- **Nothing reusable.** Phishing page templates and kit code are never published, only their hashes. CERTs, registrars,
  hosting providers and vetted researchers can request the samples.
- **No personal data.** Phone numbers that may belong to abused SIM cards or identities are masked.

## Authors

- Yassir Sbai Fahim · [LinkedIn](https://www.linkedin.com/in/yassir-sbai-fahim-7988001b6/)
- Houssam Jihaz · [LinkedIn](https://www.linkedin.com/in/houssam-jihaz-78a579265/)

Contact, sample requests and corrections: iduzzel@protonmail.com, or open an issue.

## Licence

Text and figures under CC BY 4.0, indicators and detection rules free to use, scripts under the MIT licence. See
[LICENSE.md](LICENSE.md).
