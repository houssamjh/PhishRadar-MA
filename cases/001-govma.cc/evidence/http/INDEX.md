# HTTP evidence index

Every govma.cc request/response captured through the analyst's proxy (Caido). Kit assets and the loader's inline
scripts are replaced by their SHA-256 (see `iocs/file_hashes.csv`); everything else is verbatim.

| File | Time (UTC) | Request | Status | Body bytes | User-Agent (start) | sec-ch-ua-mobile |
|---|---|---|---|---|---|---|
| [2026-11-27/5676_GET_root_200.http](2026-11-27/5676_GET_root_200.http) | 15:00:47.262 2026-11-27 | GET / | 200 | 51462 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5678_WS_upgrade_403.http](2026-11-27/5678_WS_upgrade_403.http) | 15:00:48.204 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 403 | 30 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 |  |
| [2026-11-27/5679_f44d558d_0dc4_411e_bf2d_d96e5151b9e5_png_200.http](2026-11-27/5679_f44d558d_0dc4_411e_bf2d_d96e5151b9e5_png_200.http) | 15:00:48.226 2026-11-27 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/assets/images/f44d558d-0dc4-411e-bf2d-d96e5151b9e5.png | 200 | 32213 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5680_reconnect_nonce_200.http](2026-11-27/5680_reconnect_nonce_200.http) | 15:00:49.934 2026-11-27 | GET /api/ws/reconnect-nonce?tpl=JIEYOUTEMPLATE-20261124215436-7C28&domain=govma.cc | 200 | 115 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5681_WS_upgrade_403.http](2026-11-27/5681_WS_upgrade_403.http) | 15:00:50.844 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 403 | 30 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 |  |
| [2026-11-27/5682_reconnect_nonce_200.http](2026-11-27/5682_reconnect_nonce_200.http) | 15:00:53.715 2026-11-27 | GET /api/ws/reconnect-nonce?tpl=JIEYOUTEMPLATE-20261124215436-7C28&domain=govma.cc | 200 | 115 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5683_WS_upgrade_403.http](2026-11-27/5683_WS_upgrade_403.http) | 15:00:54.648 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 403 | 30 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 |  |
| [2026-11-27/5684_reconnect_nonce_200.http](2026-11-27/5684_reconnect_nonce_200.http) | 15:00:59.632 2026-11-27 | GET /api/ws/reconnect-nonce?tpl=JIEYOUTEMPLATE-20261124215436-7C28&domain=govma.cc | 200 | 115 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5685_WS_upgrade_403.http](2026-11-27/5685_WS_upgrade_403.http) | 15:01:00.758 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 403 | 30 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 |  |
| [2026-11-27/5686_GET_root_200.http](2026-11-27/5686_GET_root_200.http) | 15:01:05.303 2026-11-27 | GET / | 200 | 51462 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5687_WS_upgrade_101.http](2026-11-27/5687_WS_upgrade_101.http) | 15:01:06.540 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 101 | 0 | Mozilla/5.0 (Linux; Android 16; Pixel 10) AppleWebKit/537.36 |  |
| [2026-11-27/5688_crypto_key_200.http](2026-11-27/5688_crypto_key_200.http) | 15:01:08.648 2026-11-27 | GET /api/crypto/key?customerId=u_k4xeaaoozimwz3zbuo | 200 | 539 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5689_com_pending_200.http](2026-11-27/5689_com_pending_200.http) | 15:01:08.658 2026-11-27 | GET /api/customer/com-pending?customerId=u_k4xeaaoozimwz3zbuo | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5693_a9k2c4a17d3f9n5q_js_200.http](2026-11-27/5693_a9k2c4a17d3f9n5q_js_200.http) | 15:01:08.966 2026-11-27 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/assets/js/a9k2c4a17d3f9n5q.js | 200 | 22725 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5694_BaseBrowserChanges_js_200.http](2026-11-27/5694_BaseBrowserChanges_js_200.http) | 15:01:08.972 2026-11-27 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/components/BaseBrowserChanges.js | 200 | 174412 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5716_com_pending_200.http](2026-11-27/5716_com_pending_200.http) | 15:01:50.546 2026-11-27 | GET /api/customer/com-pending?customerId=u_k4xeaaoozimwz3zbuo | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5718_com_pending_200.http](2026-11-27/5718_com_pending_200.http) | 15:02:05.831 2026-11-27 | GET /api/customer/com-pending?customerId=u_k4xeaaoozimwz3zbuo | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5724_com_pending_200.http](2026-11-27/5724_com_pending_200.http) | 15:25:25.219 2026-11-27 | GET /api/customer/com-pending?customerId=u_k4xeaaoozimwz3zbuo | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5725_GET_root_200.http](2026-11-27/5725_GET_root_200.http) | 15:25:40.493 2026-11-27 | GET / | 200 | 51462 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5727_WS_upgrade_403.http](2026-11-27/5727_WS_upgrade_403.http) | 15:25:41.731 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 403 | 30 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 |  |
| [2026-11-27/5728_reconnect_nonce_200.http](2026-11-27/5728_reconnect_nonce_200.http) | 15:25:43.731 2026-11-27 | GET /api/ws/reconnect-nonce?tpl=JIEYOUTEMPLATE-20261124215436-7C28&domain=govma.cc | 200 | 115 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5729_WS_upgrade_403.http](2026-11-27/5729_WS_upgrade_403.http) | 15:25:44.520 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 403 | 30 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 |  |
| [2026-11-27/5730_reconnect_nonce_200.http](2026-11-27/5730_reconnect_nonce_200.http) | 15:25:47.496 2026-11-27 | GET /api/ws/reconnect-nonce?tpl=JIEYOUTEMPLATE-20261124215436-7C28&domain=govma.cc | 200 | 115 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5731_WS_upgrade_403.http](2026-11-27/5731_WS_upgrade_403.http) | 15:25:48.361 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 403 | 30 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 |  |
| [2026-11-27/5732_reconnect_nonce_200.http](2026-11-27/5732_reconnect_nonce_200.http) | 15:25:53.321 2026-11-27 | GET /api/ws/reconnect-nonce?tpl=JIEYOUTEMPLATE-20261124215436-7C28&domain=govma.cc | 200 | 115 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?0
 |
| [2026-11-27/5733_WS_upgrade_403.http](2026-11-27/5733_WS_upgrade_403.http) | 15:25:54.517 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 403 | 30 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 |  |
| [2026-11-27/5734_reconnect_nonce_200.http](2026-11-27/5734_reconnect_nonce_200.http) | 15:26:03.614 2026-11-27 | GET /api/ws/reconnect-nonce?tpl=JIEYOUTEMPLATE-20261124215436-7C28&domain=govma.cc | 200 | 115 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5735_WS_upgrade_101.http](2026-11-27/5735_WS_upgrade_101.http) | 15:26:04.359 2026-11-27 | GET /ws/user?nonce=<32-hex nonce>&userId=u_k4xeaaoozimwz3zbuo&domain=govma.cc | 101 | 0 | Mozilla/5.0 (Linux; Android 16; Pixel 10) AppleWebKit/537.36 |  |
| [2026-11-27/5736_crypto_key_200.http](2026-11-27/5736_crypto_key_200.http) | 15:26:06.591 2026-11-27 | GET /api/crypto/key?customerId=u_k4xeaaoozimwz3zbuo | 200 | 539 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5737_com_pending_200.http](2026-11-27/5737_com_pending_200.http) | 15:26:06.595 2026-11-27 | GET /api/customer/com-pending?customerId=u_k4xeaaoozimwz3zbuo | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5752_submit_200.http](2026-11-27/5752_submit_200.http) | 15:27:25.979 2026-11-27 | POST /api/customer/submit | 200 | 161 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5753_a9k2c5b28e6g1n7p_js_200.http](2026-11-27/5753_a9k2c5b28e6g1n7p_js_200.http) | 15:27:26.964 2026-11-27 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/assets/js/a9k2c5b28e6g1n7p.js | 200 | 26321 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5755_submit_200.http](2026-11-27/5755_submit_200.http) | 15:27:45.142 2026-11-27 | POST /api/customer/submit | 200 | 161 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5756_a9k2c6d39f7h2n8r_js_200.http](2026-11-27/5756_a9k2c6d39f7h2n8r_js_200.http) | 15:27:46.418 2026-11-27 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/assets/js/a9k2c6d39f7h2n8r.js | 200 | 24508 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-11-27/5758_submit_200.http](2026-11-27/5758_submit_200.http) | 15:28:32.437 2026-11-27 | POST /api/customer/submit | 200 | 163 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/2_GET_root_200.http](2026-12-02/2_GET_root_200.http) | 19:39:37.048 2026-12-02 | GET / | 200 | 51462 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/3_WS_upgrade_101.http](2026-12-02/3_WS_upgrade_101.http) | 19:39:38.150 2026-12-02 | GET /ws/user?nonce=<32-hex nonce>&userId=u_pvbo5bnrzfmx6j563h&domain=govma.cc | 101 | 0 | Mozilla/5.0 (Linux; Android 14; Pixel 9 Pro) AppleWebKit/537 |  |
| [2026-12-02/4_f44d558d_0dc4_411e_bf2d_d96e5151b9e5_png_304.http](2026-12-02/4_f44d558d_0dc4_411e_bf2d_d96e5151b9e5_png_304.http) | 19:39:38.204 2026-12-02 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/assets/images/f44d558d-0dc4-411e-bf2d-d96e5151b9e5.png | 304 | 0 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/5_crypto_key_200.http](2026-12-02/5_crypto_key_200.http) | 19:39:40.293 2026-12-02 | GET /api/crypto/key?customerId=u_pvbo5bnrzfmx6j563h | 200 | 539 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/6_com_pending_200.http](2026-12-02/6_com_pending_200.http) | 19:39:40.303 2026-12-02 | GET /api/customer/com-pending?customerId=u_pvbo5bnrzfmx6j563h | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/8_a9k2c4a17d3f9n5q_js_304.http](2026-12-02/8_a9k2c4a17d3f9n5q_js_304.http) | 19:39:40.494 2026-12-02 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/assets/js/a9k2c4a17d3f9n5q.js | 304 | 0 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/9_BaseBrowserChanges_js_304.http](2026-12-02/9_BaseBrowserChanges_js_304.http) | 19:39:40.496 2026-12-02 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/components/BaseBrowserChanges.js | 304 | 0 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/29_com_pending_200.http](2026-12-02/29_com_pending_200.http) | 19:40:03.216 2026-12-02 | GET /api/customer/com-pending?customerId=u_pvbo5bnrzfmx6j563h | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/32_submit_200.http](2026-12-02/32_submit_200.http) | 19:40:42.252 2026-12-02 | POST /api/customer/submit | 200 | 161 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/33_a9k2c5b28e6g1n7p_js_304.http](2026-12-02/33_a9k2c5b28e6g1n7p_js_304.http) | 19:40:43.931 2026-12-02 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/assets/js/a9k2c5b28e6g1n7p.js | 304 | 0 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/36_submit_200.http](2026-12-02/36_submit_200.http) | 19:40:53.000 2026-12-02 | POST /api/customer/submit | 200 | 161 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/37_a9k2c6d39f7h2n8r_js_304.http](2026-12-02/37_a9k2c6d39f7h2n8r_js_304.http) | 19:40:54.248 2026-12-02 | GET /templates/JIEYOUTEMPLATE-20261124215436-7C28/assets/js/a9k2c6d39f7h2n8r.js | 304 | 0 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/40_submit_200.http](2026-12-02/40_submit_200.http) | 19:41:28.219 2026-12-02 | POST /api/customer/submit | 200 | 163 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/41_com_pending_200.http](2026-12-02/41_com_pending_200.http) | 19:42:29.541 2026-12-02 | GET /api/customer/com-pending?customerId=u_pvbo5bnrzfmx6j563h | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/42_com_pending_200.http](2026-12-02/42_com_pending_200.http) | 19:42:36.176 2026-12-02 | GET /api/customer/com-pending?customerId=u_pvbo5bnrzfmx6j563h | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/43_com_pending_200.http](2026-12-02/43_com_pending_200.http) | 19:42:44.241 2026-12-02 | GET /api/customer/com-pending?customerId=u_pvbo5bnrzfmx6j563h | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/44_GET_Payment_page_200.http](2026-12-02/44_GET_Payment_page_200.http) | 19:42:45.805 2026-12-02 | GET /Payment-sf5s6df | 200 | 51462 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/45_WS_upgrade_101.http](2026-12-02/45_WS_upgrade_101.http) | 19:42:47.088 2026-12-02 | GET /ws/user?nonce=<32-hex nonce>&userId=u_pvbo5bnrzfmx6j563h&domain=govma.cc | 101 | 0 | Mozilla/5.0 (Linux; Android 14; Pixel 9 Pro) AppleWebKit/537 |  |
| [2026-12-02/46_crypto_key_200.http](2026-12-02/46_crypto_key_200.http) | 19:42:49.342 2026-12-02 | GET /api/crypto/key?customerId=u_pvbo5bnrzfmx6j563h | 200 | 539 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |
| [2026-12-02/48_com_pending_200.http](2026-12-02/48_com_pending_200.http) | 19:42:49.344 2026-12-02 | GET /api/customer/com-pending?customerId=u_pvbo5bnrzfmx6j563h | 200 | 65 | Mozilla/5.0 (Linux; Android 4.4.2; Nexus 4 Build/KOT49H) App | ?1
 |

What to look at first:
* `2026-11-27/5676_GET_root_200.http` vs `5678_WS_upgrade_403.http`: the page request (Android UA, desktop client hints) gets the loader, the WebSocket upgrade with a Windows UA gets `403 {"error":"device not allowed"}`.
* `5687_WS_upgrade_101.http`: the same upgrade with an Android UA is accepted.
* `5688_crypto_key_200.http` and `5736_crypto_key_200.http`: the same RSA key 25 minutes apart, bound to the customer id.
* `5758_submit_200.http`: the card step answers `buttonType: await_instruct`: the page now waits for the operator.
