# Hunting queries (to find more of this cluster)

## urlscan.io (search box or /api/v1/search/?q=)
* `ip:"94.183.182.143"` - everything scanned on the server (24 hits on 2026-12-03)
* `page.ip:"43.164.197.64"` - the second server (visacsv.cc)
* `filename:"JIEYOUTEMPLATE"` (96 scans on 3 Dec 2026, about 45 hosts: see infrastructure/tier4_same_kit_other_targets.csv)
* `filename:"JIEYOUTEMPLATE-"` or `filename:"a9k2c4a17d3f9n5q.js"` - same template on other hosts (needs a scan that got past the cloaking)
* `hash:735ead419749af0f64ab1cc594c631e0c6e7342fd33c6830faaa660f4005e022` - static step script (same for any SHA-256 in file_iocs.csv marked "Static file")
* `page.url:"ln.run"` and `task.url:"ln.run"` - shortener used for the Visa domains
* `domain:/visa.{2,4}cr\.(cc|com)/` (Pro) - the Visa naming pattern

## Certificate Transparency (crt.sh / Cert Spotter / Censys)
* New certs matching `visa*cr*.cc`, `visa*cr*.com`, `visasv*.cc`, `*-gt.com`, `gov*.cc` issued by Let's Encrypt
* SPKI and cert fingerprints in infrastructure/tls/ct_certificates_all_domains.csv (each cert has its own key: no key reuse seen)

## Passive DNS / DNS
* Domains whose A record is 94.183.182.143 or 43.164.197.64
* Registrations on Gname / Dynadot / GMO / Rumahweb that use the `share-dns` name servers **and** a brand + country-code pattern (`visa?cr`, `gov<cc>`)

## Shodan / FOFA / Censys (the server hides from scanners, so expect few hits)
* Favicon: Shodan `http.favicon.hash:-1444066094`, FOFA `icon_hash="-1444066094"`
* Decoy titles used by the kit: `"Modern Living — Slow ideas for a faster world"`, `"Studio Works — Design notes from a small"`, `"Dev Notes — Engineering thoughts"` (urlscan `page.title:"..."`)
* **SSH host keys** (best pivot: they survive domain changes): ECDSA `44:eb:ed:93:1e:41:a4:9c:c7:33:da:85:86:08:1b:01`,
  ED25519 `2b:38:0f:52:7a:36:e9:36:85:81:91:8c:09:64:3c:91`. Shodan: search the fingerprint string; Censys: `services.ssh.server_host_key.fingerprint_sha256` needs the SHA-256 form (run `ssh-keyscan 94.183.182.143 | ssh-keygen -lf -` to get it)
* Shodan: `http.html:"__WS_POW_SEED__"` , `"请求未携带token"` , `port:8800 "10002"`
* FOFA: `body="JIEYOUTEMPLATE"` || `body="__WS_POW_SEED__"` || `body="data-jy-block-id"`
* Censys: `services.http.response.body: "__WS_POW_DIFF__"`

## Live check with a mobile UA from a Moroccan IP (passive, single request)
```bash
curl -s -A "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1" \
     https://<domain>/ | grep -oE "JIEYOUTEMPLATE-[0-9A-Z-]+|__WS_POW_DIFF__ *= *[0-9]+" | sort -u
```
