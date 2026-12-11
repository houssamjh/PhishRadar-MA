# WebSocket transcript, 2 December 2026 (66 frames)

Captured with Brave + DevTools device emulation (Android). `page_content` bodies and the `_loader_js` runtime are
replaced by size + SHA-256; `customer_sync` ciphertexts are truncated. Everything else is verbatim.

| # | t+ (s) | Dir | Bytes | Type | Payload (shortened) |
|---|---|---|---|---|---|
| 0 | 0.0 | server → client | 63 | `identity` | `{"userId": "u_pvbo5bnrzfmx6j563h"}` |
| 1 | 0.001 | server → client | 92 | `ws_challenge` | `{"difficulty": 3, "seed": "e85797a1cab0783aa64d8b5882e949dc"}` |
| 2 | 0.001 | client → server | 58 | `ws_challenge_response` | `{"nonce": "87d"}` |
| 3 | 0.301 | server → client | 54 | `session_ready` | `{"preloadCss": null}` |
| 4 | 1.371 | server → client | 311724 | `asset_content` | `{"_common_css": null, "_common_js": null, "_loader_js": {"css": "", "html": "", "js": "[withheld: 296816 by...` |
| 5 | 1.565 | server → client | 264580 | `page_content` | `{"bankLogo": "[withheld: 5878 bytes, SHA-256 aabebd57324c7fb1089cb99ba26edf42a9a31ee4cbce320fe2b84acbd9786e...` |
| 6 | 2.186 | client → server | 983 | `customer_sync` | `{"key": "f+RbRtqwFDPDEStLRVykfRMxxMWWdK0FuwffXEDU...(344 chars)", "iv": "7n2/pFWMQc9i9aVu", "data": "kCJb1U...` |
| 7 | 2.186 | client → server | 1255 | `customer_sync` | `{"key": "AYC/po9BtUxzOF9NNynnymmofw1v3HlEvqm21gN5...(344 chars)", "iv": "+Q7sWGPrlXsXDsaU", "data": "owQDF0...` |
| 8 | 2.294 | client → server | 1255 | `customer_sync` | `{"key": "sBP3IPcqItZI3aWI8wuXeMt/kT1eGQnbIcVAIsiK...(344 chars)", "iv": "93qc2S7F9TNzZyTs", "data": "VFVLQ7...` |
| 9 | 20.375 | client → server | 59 | `page_request` | `{"page": "Ticket-s3fs3f5"}` |
| 10 | 20.716 | server → client | 101221 | `page_content` | `{"bankLogo": "[withheld: 5878 bytes, SHA-256 aabebd57324c7fb1089cb99ba26edf42a9a31ee4cbce320fe2b84acbd9786e...` |
| 11 | 20.723 | client → server | 1291 | `customer_sync` | `{"key": "TSz0cwCHpgAKkUpUBcPT2unhu2VEj6PVYNkpWW9u...(344 chars)", "iv": "TJpAHbpC5atg2C2w", "data": "AgvciD...` |
| 12 | 23.754 | client → server | 60 | `page_request` | `{"page": "Payment-sf5s6df"}` |
| 13 | 24.117 | server → client | 183968 | `page_content` | `{"bankLogo": "[withheld: 5878 bytes, SHA-256 aabebd57324c7fb1089cb99ba26edf42a9a31ee4cbce320fe2b84acbd9786e...` |
| 14 | 24.137 | client → server | 1295 | `customer_sync` | `{"key": "lGP6BRwfDjuv/Y+NP5Da7my6lg8DcDjSnXvLMgdH...(344 chars)", "iv": "9dMebPpsT2+DTSYL", "data": "HrApGk...` |
| 15 | 27.38 | client → server | 603 | `customer_sync` | `{"key": "VzVbGy+1XqYcVvB8QnIhmFtsqpntj2SLfZqfhKb2...(344 chars)", "iv": "J8ClnHGSD0Sqx+3T", "data": "rQ1b9y...` |
| 16 | 27.966 | client → server | 607 | `customer_sync` | `{"key": "YeiWK+C/MLW2Te9sxMpfKa6TjlCauJSl9/pTCx5R...(344 chars)", "iv": "sJMlezI2RcbfFpjE", "data": "LSJe0U...` |
| 17 | 29.376 | client → server | 611 | `customer_sync` | `{"key": "JSaVbsc+IxKXItvGAXRRSY4BFaR8sRkciVLzf5PO...(344 chars)", "iv": "9QLVtoseOqzbuLAH", "data": "OGQebP...` |
| 18 | 29.738 | client → server | 611 | `customer_sync` | `{"key": "jnLBRISfm0XHHz6BA+zzxznWmYVlRbeB52uKI130...(344 chars)", "iv": "flUJR/nD+6liwdCF", "data": "Gh4u7Z...` |
| 19 | 31.307 | client → server | 619 | `customer_sync` | `{"key": "cM+va5a2hOJw9OYL9bLVG1dhlTKaaOWdCfQ+kpZW...(344 chars)", "iv": "mEX1D5fbTZ22qSO7", "data": "9pzqFU...` |
| 20 | 31.384 | client → server | 28 | `ping` | `{}` |
| 21 | 31.638 | server → client | 36 | `pong` | `1796240937` |
| 22 | 32.296 | client → server | 623 | `customer_sync` | `{"key": "C7rQIZYUvrtoCfdWTVDXZ9KPO9XEezcHwckiT47B...(344 chars)", "iv": "QKv45CJon3ZEoIde", "data": "2KzLGW...` |
| 23 | 32.812 | client → server | 623 | `customer_sync` | `{"key": "PLyJW64iksH2z7oRYco3PZRQ024Am+kPYIDPmO0f...(344 chars)", "iv": "gutOTVmuRHrc7S+i", "data": "+LnodM...` |
| 24 | 34.199 | client → server | 623 | `customer_sync` | `{"key": "EHAIv1ZW0PhzHZVrWCt5+UMszLYNbF5d5DgSzt6+...(344 chars)", "iv": "Jc6TEI1pPYUz5M8R", "data": "AvoDwC...` |
| 25 | 36.175 | client → server | 651 | `customer_sync` | `{"key": "dQMMEMq34R1BKsRRPxyx06NvGN0Fzc+ODKX7IhwN...(344 chars)", "iv": "yksC4bE2bTJOpzTY", "data": "169FD4...` |
| 26 | 36.726 | client → server | 655 | `customer_sync` | `{"key": "DGuzr5hQJ7KWk+0BiK5gHUX2B88MuZNJX5sSM9cX...(344 chars)", "iv": "yCSg2SRaosgy6hMM", "data": "RHraiS...` |
| 27 | 37.304 | client → server | 655 | `customer_sync` | `{"key": "XMMlRBdU+r1NCnW+5/mmOn/xgE/IQ2zysMJ4GsFo...(344 chars)", "iv": "s7laMDYMS6/OqVEg", "data": "PZsoRO...` |
| 28 | 37.655 | client → server | 655 | `customer_sync` | `{"key": "jdDIxlqePq9njlWMOv+DsmJAEaibS8pt4Jzyxj5W...(344 chars)", "iv": "ksexcvFMdZHcqZP8", "data": "C1KUSH...` |
| 29 | 38.174 | client → server | 659 | `customer_sync` | `{"key": "dBsopKQEPHwuYN1uGRSUy4NfS4ANajIENLgu75cZ...(344 chars)", "iv": "xrTxz4ZOAqjviWbH", "data": "7GUHcV...` |
| 30 | 38.902 | client → server | 655 | `customer_sync` | `{"key": "gj6EE9IyqAn9CTYRykpG9eF2NY3h4WfEXYZA6Otd...(344 chars)", "iv": "7fXd0hPFGZ5iJWo0", "data": "8HjxBt...` |
| 31 | 39.459 | client → server | 659 | `customer_sync` | `{"key": "PkjDuOr4fIqHuPrFB6MjI1cfyNyaQ2pksG/CcUAY...(344 chars)", "iv": "c/CMI+knf8iM1ndB", "data": "Rdmv9M...` |
| 32 | 40.637 | client → server | 659 | `customer_sync` | `{"key": "nBQcWNm7CKs+0AaJYJ2DymJ4R6l20xDDh/27BO5D...(344 chars)", "iv": "dWgLLrpUcPYKjCSQ", "data": "/rxm9e...` |
| 33 | 43.728 | client → server | 659 | `customer_sync` | `{"key": "bXvKXC0TbXEnZKIvdIIKxefmPq66ZHj+v7f2Ai/3...(344 chars)", "iv": "5p/PsTrpVfm7tXTl", "data": "GsMTuQ...` |
| 34 | 44.562 | client → server | 655 | `customer_sync` | `{"key": "QZ+Mq4opkRdDWxY633poj/NGsbGJslhkE8TA3sFQ...(344 chars)", "iv": "4dJpN/zIN+IOISqb", "data": "gC7PAl...` |
| 35 | 44.981 | client → server | 655 | `customer_sync` | `{"key": "XNMYojnzhJJkdEBKKa4705UNZpQluOuuriDs49+M...(344 chars)", "iv": "m3n6CZcKFoRbv5QG", "data": "cRRI2f...` |
| 36 | 46.043 | client → server | 655 | `customer_sync` | `{"key": "Wn/F0xfLbiB2/hbcKg4kDlrraXpS91V9W2kDpFMV...(344 chars)", "iv": "ChC71B4cQICNHN9Q", "data": "9s2mdh...` |
| 37 | 46.951 | client → server | 655 | `customer_sync` | `{"key": "tvd36mOwhOqY3fwzZ6hA7tzjACWYUIlqxgWwPMoT...(344 chars)", "iv": "x05wSB87PdGmvDKt", "data": "VZHjJL...` |
| 38 | 48.176 | client → server | 679 | `customer_sync` | `{"key": "rE2Y+NWNbrffYR8yQ5+vDWhjdEW+SgvGpTGwrY49...(344 chars)", "iv": "e/WrLZ9TvwWBoDML", "data": "n2cx1V...` |
| 39 | 49.169 | client → server | 679 | `customer_sync` | `{"key": "Pr+L8SwdalDKBLeCV69V57BuvgwbbOF95Btq8XR/...(344 chars)", "iv": "g6cSn0haa+KB7kEV", "data": "WDXVpf...` |
| 40 | 50.265 | client → server | 679 | `customer_sync` | `{"key": "vYUQ32n5jv3Vy+Aa2uHGyaac7Pol8FF3s3c0FS3z...(344 chars)", "iv": "UNoyBy7gx78zNXca", "data": "BwNW95...` |
| 41 | 50.959 | client → server | 679 | `customer_sync` | `{"key": "aVJXixD6hqgg6VGr/iPef2efeWycoNIyLF8B6ms4...(344 chars)", "iv": "I1Mth4Aj2wBMk6fG", "data": "kMs6L9...` |
| 42 | 52.535 | client → server | 679 | `customer_sync` | `{"key": "avvHK65coHNdeE0PrU2u0zloAuPYWJXCC6aN0bfj...(344 chars)", "iv": "JxiKXvl/eWA9lqY7", "data": "X84h3y...` |
| 43 | 53.38 | client → server | 675 | `customer_sync` | `{"key": "aNjUOup4ok7ZD+dHEjVCjSCVIzrzwiMHqfv1cxE1...(344 chars)", "iv": "z3rxA4Vi10PCrqPO", "data": "q6cmYd...` |
| 44 | 54.511 | client → server | 679 | `customer_sync` | `{"key": "mikh7Ft5BxGDKEck9Tc7HFODwnQLCVUdo5VYKlzd...(344 chars)", "iv": "cFVL1MlecKrzCm3J", "data": "6rj85S...` |
| 45 | 55.173 | client → server | 679 | `customer_sync` | `{"key": "pvtv1HzoGU2mSMGbUYJ1WsIbb4gSWHXuaMfNgV9h...(344 chars)", "iv": "8z7ZydUwHtt7YLK3", "data": "FMDDH8...` |
| 46 | 55.869 | client → server | 679 | `customer_sync` | `{"key": "N9FFXLt1yDgAiZUBfol4pt2HaXfio0Uiw+txEHrG...(344 chars)", "iv": "0eS0aiiwrn8TyWyw", "data": "olwRvh...` |
| 47 | 56.585 | client → server | 679 | `customer_sync` | `{"key": "vgYO+IONBoE7alsaaGipzTgQvvyG0FqczlPQ2rXy...(344 chars)", "iv": "LUYanhSFck21XCqb", "data": "KeWMT3...` |
| 48 | 57.755 | client → server | 679 | `customer_sync` | `{"key": "rlINGUsOYfTPl+0+qMfQHaHb/vPL++SL/Lc5rxag...(344 chars)", "iv": "pmfK2JvT+6Z7fpLi", "data": "9uswdN...` |
| 49 | 59.404 | client → server | 679 | `customer_sync` | `{"key": "sha2DitF57+1aIxV02987aIiUPMfRsmaOPiiOQHy...(344 chars)", "iv": "Pu6T1haJXAOEwj1M", "data": "0vHtP1...` |
| 50 | 61.165 | client → server | 679 | `customer_sync` | `{"key": "YAkMhUvlq6lvz3hIIuCIwXlPt+xSy4bEK7idAI5E...(344 chars)", "iv": "TftRDqgYnLwL7kkV", "data": "IPP31x...` |
| 51 | 61.388 | client → server | 28 | `ping` | `{}` |
| 52 | 61.711 | server → client | 36 | `pong` | `1796240967` |
| 53 | 62.492 | client → server | 679 | `customer_sync` | `{"key": "fGaC4ff6yOAkvccefqE+9cI+n63pP4S8z4jwMub7...(344 chars)", "iv": "M0Jnn6AcqdseJmEO", "data": "s5KcrW...` |
| 54 | 63.258 | client → server | 679 | `customer_sync` | `{"key": "Jd+g/Ma2NVLnE8kpP7CR07xNsQ/hpLfd6t5UTI03...(344 chars)", "iv": "BzaptgSmCEBmtEZ1", "data": "SXdwc4...` |
| 55 | 64.656 | client → server | 675 | `customer_sync` | `{"key": "fvigy7Jc7+eLr3Bg5lt2qRUh7f1YWuHFL/yv0P8P...(344 chars)", "iv": "QBpwWII9HGbHH/17", "data": "JbVry4...` |
| 56 | 65.613 | client → server | 683 | `customer_sync` | `{"key": "FHySBbYVd5F8gZHxEKIFCAhWZ/RbENGId/5f4nVS...(344 chars)", "iv": "zEXtfPlZ3FuCtBOP", "data": "MXd+6J...` |
| 57 | 66.475 | client → server | 679 | `customer_sync` | `{"key": "voc3YTptCVRVVaFPQylOO/65XjyAgI2SDgKIH3s3...(344 chars)", "iv": "/NAYQXS4M2GTEzgG", "data": "bS55Vu...` |
| 58 | 66.987 | client → server | 683 | `customer_sync` | `{"key": "H6aw/o6rm9kubbPdDycS481nkqZF2FLsdAHIKvoZ...(344 chars)", "iv": "tVvQN/CLc5RGNkBy", "data": "FS2DGB...` |
| 59 | 68.585 | client → server | 683 | `customer_sync` | `{"key": "k5ypnURRJuZ4JupUyx5kLzju+Ee3kARiXoRxxjDg...(344 chars)", "iv": "ESMsaDooMpa1oOFU", "data": "oMh5Sg...` |
| 60 | 69.501 | client → server | 683 | `customer_sync` | `{"key": "douQPVark/pu103NNDFEJVZw/1dkeJOzdDygMpHp...(344 chars)", "iv": "3RVV1b5sqM1cHQyt", "data": "G8fCTx...` |
| 61 | 70.689 | client → server | 695 | `customer_sync` | `{"key": "JLpfeAABpnZ4gauFKvdqa+kVzPyhhxqJ0+Bsr5oN...(344 chars)", "iv": "MKtTLohFVEZDWQ16", "data": "FODIvk...` |
| 62 | 72.101 | client → server | 695 | `customer_sync` | `{"key": "RM1cwhtMvPb3AUCejQIT+1DK/+xA738vykvo+N8N...(344 chars)", "iv": "uOqCqd63Z9f3Msx1", "data": "rqVca7...` |
| 63 | 73.293 | server → client | 124 | `submit_ack` | `{"message": "Your submission has been received.", "submitId": "submit-1796240978468-ngsfe7t75"}` |
| 64 | 91.386 | client → server | 28 | `ping` | `{}` |
| 65 | 91.613 | server → client | 36 | `pong` | `1796240997` |
