# Diagrams (Mermaid sources)

PNG versions are in [`figures/`](figures): fig13 (cloaking), fig14 (session), fig15 (cluster).

## Cloaking decision path

```mermaid
flowchart TD
    A[Request to https://govma.cc] --> B{Moroccan IP?}
    B -- no --> X1[403 Service not available in your region]
    B -- yes --> C{Browser client?}
    C -- no --> X2[403, same page: curl and scripts]
    C -- yes --> D{Phone User-Agent?}
    D -- no --> X3[200 decoy blog Modern Living]
    D -- yes --> E{Path the kit serves?}
    E -- no --> X4[200 same decoy, never 404]
    E -- yes --> F[Loader page: spinner, nonce, PoW seed]
    F --> G{Phone UA on WebSocket upgrade?}
    G -- no --> X5["403 {error: device not allowed}"]
    G -- yes --> H[PoW solved, kit pages pushed over WebSocket]
    T[/api/proxy/*/] --> X6[Fake directory listings, rotating server banner]
    I[Bare IP] --> X7[Decoy Dev Notes]
```

## One victim session

```mermaid
sequenceDiagram
    participant V as Victim phone
    participant H as govma.cc HTTP
    participant W as govma.cc WebSocket
    participant O as Operator (inferred)
    V->>H: GET / (phone UA, Moroccan IP)
    H-->>V: loader (nonce, PoW seed, difficulty 3)
    V->>W: upgrade /ws/user?nonce&userId (UA checked again)
    W-->>V: identity, ws_challenge {seed}
    V->>W: ws_challenge_response {nonce}
    W-->>V: session_ready, asset_content (_loader_js)
    W-->>V: page_content (home, fine, card form)
    V->>H: GET /api/crypto/key?customerId=u_...
    V->>W: customer_sync x45 (AES-GCM + RSA-OAEP)
    W-->>O: fields arrive live
    V->>H: POST /api/customer/submit
    H-->>V: buttonType await_instruct
    V->>H: poll /api/customer/com-pending
    O->>W: instruction
    W-->>V: instruct (otp, voice_otp, dtmf, qrcode)
    V->>W: instruct_ack (encrypted)
    Note over V: on approval, redirect to amendes.justice.gov.ma after 5 s
```

## Cluster

```mermaid
flowchart LR
    subgraph T1[Tier 1: same operator, share-dns, Let's Encrypt]
      S1[94.183.182.143 AS56971<br/>govma.cc + 16 domains]
      S2[43.172.64.235 Tencent<br/>10 domains]
      S3[43.164.197.64 Tencent<br/>4 domains]
    end
    T1 --> T2[Tier 2: 6 domains behind Cloudflare<br/>ln.run links, shared CF account]
    T1 -.-> T3[Tier 3: 41 same-kit domains<br/>other infrastructure, review only]
```
