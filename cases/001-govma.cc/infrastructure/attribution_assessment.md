# Attribution assessment (as of 2026-12-03)

## Short answer
A **financially motivated, Chinese-speaking phishing-as-a-service ecosystem**, very likely the kit sold as **"Jieyou"**,
used by an operator (or a hosting tenant of the kit vendor) that runs **at least 14 domains across three countries** (31 after the 3 Dec hunt, four countries: see HUNT_2026-12-03.md):
Morocco (Ministry of Justice traffic fines), Costa Rica (Visa, Banco Popular) and Guatemala (Apple ID).
**No evidence points to a state agency or an APT.** Nothing here is espionage tradecraft: the goal is card data and
real-time OTP capture.

## What supports it
| Observation | Weight |
|---|---|
| Template folder `JIEYOUTEMPLATE-20261124215436-7C28`, `jy` prefix on every function, attribute, storage key (`__jyAesGcmEncrypt`, `data-jy-sync`, `__JY_GEO_LOCATION__`) | Strong link to the Jieyou kit family. Google Threat Intelligence named "Jieyou" on 16 Nov 2026 (LLM chatbot added June 2026, https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold) but published no IOCs, so this is a name match, not a hash match |
| Chinese strings: page notes 首页 / 罚单页 / 填卡页, port-8800 API error `请求未携带token, 无权限访问` | Chinese-speaking developers |
| Operator console features: live keystroke sync, `await_instruct`, OTP / voice OTP / DTMF / QR prompts pushed by the operator | Same "real-time operator" model as other Chinese-language smishing kits |
| Same server, same name-server family, same Let's Encrypt habits for govma.cc and 13 Visa / Banco Popular / Apple domains | High confidence the domains share infrastructure (12 resolve to 94.183.182.143 today) |
| Leased IP space (Gold IP / CGI Global / CloudBackbone), cheap TLDs, five registrars | Commodity cybercrime hosting |

## Limits
* Shared server does **not** prove a single operator: PhaaS vendors often host several customers on one node. Treat
  "same operator" as **moderate** confidence, "same kit / same hosting" as **high**.
* The kit developer and the person who sent the SMS are probably different actors.
* The Iranian geolocation of the IP in Shodan is a block-history artifact (see infrastructure/infrastructure_notes.md).
* No access to the operator panel was attempted; nothing here identifies a person.
