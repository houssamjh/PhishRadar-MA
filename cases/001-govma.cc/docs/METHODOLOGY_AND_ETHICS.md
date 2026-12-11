# Methodology, handling and ethics

## Timeline of the work (UTC)

| Date | Step |
|---|---|
| 26 Nov 2026 | SMS received; domain registered at 14:52:30, certificate logged at 14:55:49 |
| 27 Nov | First interaction: cloaking tests from Morocco and through a VPN, full kit session through a Caido proxy (35 requests), passive DNS / WHOIS / Shodan, one nmap service scan of the host |
| 2 Dec | Second session recorded as a browser HAR with WebSocket frames (66 frames); kit runtime and page templates hashed |
| 3 Dec | Passive hunt for related domains: RDAP, DNS, Certificate Transparency, urlscan, OTX passive DNS |
| 7 Dec | Report sent to DGSSI / maCERT (TLP:AMBER): technical report, IOCs, detection rules, IOAs, evidence hashes |
| 12 Dec | Publication of this repository |

## What we did

- Interacted with govma.cc only, from a Moroccan connection, with a test plate and test card values that do not exist
  ([fig21](figures/fig21_test_plate.png)). No real personal or payment data was entered.
- Recorded traffic with an intercepting proxy (Caido) and the browser's HAR export, WebSocket frames included.
- Ran one nmap service scan and a short content discovery on the host to understand the cloaking. Both were answered by
  decoys and tarpits.
- On TCP/8800, sent unauthenticated requests only. No login, token guessing or exploitation.
- Looked up the 30 other domains passively only (registries, DNS, CT logs, urlscan, threat-intel feeds). We did not
  open the other phishing sites.

## Tools used

| Step                              | Tool                                                                                                          |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Interception and evidence capture | Caido (HTTP + WebSocket history), browser DevTools (device emulation, HAR export)                             |
| Cloaking tests                    | curl, a VPN exit outside Morocco                                                                              |
| Host and content discovery        | nmap (`-sC -sV`), dirsearch                                                                                   |
| Domain and infrastructure lookups | whois / RDAP, Shodan, urlscan.io, Certificate Transparency (crt.sh, Cert Spotter), AlienVault OTX passive DNS |
| Analysis                          | Python scripts in [`../tools/`](../tools)                                                                     |

## What is published

| Published | Why |
|---|---|
| HTTP request/response transcripts, headers verbatim | reproduce the cloaking and the API |
| WebSocket control frames verbatim | reproduce the protocol |
| Decoy pages, complete | they are a hunting pivot and contain nothing harmful |
| Screenshots of the kit pages, stamped "PHISHING PAGE" | show what victims see |
| Code excerpts of the runtime | explain the mechanisms |
| Hashes of every kit file | detect the kit without distributing it |
| Domains, IPs, certificates, SSH host keys, STIX | block and hunt |

## What is withheld

| Withheld | Replaced by |
|---|---|
| Page templates (HTML/CSS/JS of the three Ministry pages, card form) | SHA-256 + size |
| The 297 KB kit runtime and the three step scripts | SHA-256 + excerpts |
| Brand images and logos pushed by the kit | SHA-256 |
| Ciphertexts beyond 40-48 characters | truncation (they hold only test data) |
| Raw proxy exports and the HAR | contain unrelated traffic from the analyst's machine |
| Analyst workstation details | blacked out in screenshots |
| The SMS sender's phone number | masked: the line may belong to someone whose SIM or identity was abused; full number sent to DGSSI / maCERT |

A clean copy of a government payment page and the runtime that drives it are reusable phishing assets. **CERTs,
registrars, hosting providers and vetted researchers can request the samples**: iduzzel@protonmail.com. Samples are shared as an
encrypted archive with the hashes listed in [`../iocs/file_hashes.csv`](../iocs/file_hashes.csv).

## Integrity

The original captures are kept
unmodified with a chain-of-custody record and are available to the authorities on request.

## Confidence language

- **Observed**: seen in our own captures.
- **From the code**: present in the captured runtime, not seen in action (the operator steps).
- **Passive data**: from registries, DNS, CT, urlscan or feeds, as of 3 Dec 2026.
- **Assessed**: our interpretation, with the evidence and its weight listed.

## TLP

This repository is **TLP:CLEAR**. The full case file (raw captures, all screenshots, chain of custody) went to DGSSI as
**TLP:AMBER**.
