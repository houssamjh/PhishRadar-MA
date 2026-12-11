rule PhaaS_JIEYOU_TrafficFine_Landing
{
    meta:
        description = "Loader page of the JY smishing kit seen on govma.cc (Moroccan traffic-fine lure)"
        reference   = "govma.cc, 2026-11-27"
        confidence  = "medium - built from one kit sample"
    strings:
        $v1 = "window.__OFFICIAL_WEBSITE__" ascii
        $v2 = "window.__WS_POW_SEED__" ascii
        $v3 = "window.__WS_POW_DIFF__" ascii
        $v4 = "window.__WS_NONCE__" ascii
        $v5 = "window.__RETURN_ALWAYS_HOME__" ascii
        $k1 = "JIEYOUTEMPLATE-" ascii
        $k2 = "data-jy-block-id" ascii
        $k3 = "jy-select-native" ascii
        $k4 = "__jySha256Bytes" ascii
        $k5 = "__jyImportRsaSpki" ascii
        $k6 = "__JY_APPLY_HTML_LANG__" ascii
    condition:
        filesize < 1MB and (3 of ($v*) or (1 of ($k*) and 1 of ($v*)) or 3 of ($k*))
}

rule PhaaS_JIEYOU_Runtime
{
    meta:
        description = "JY / Jieyou kit runtime (_loader_js) pushed over the WebSocket after the proof-of-work"
        reference   = "govma.cc, 2026-12-02; runtime SHA-256 in iocs/file_hashes.csv"
        confidence  = "medium - built from one runtime version"
    strings:
        $a1 = "__JY_ACCESS_DENIED__" ascii
        $a2 = "__jy_payment_result__" ascii
        $a3 = "jy-btn-loading" ascii
        $a4 = "_jy_uid" ascii
        $b1 = "_encryptedTypes" ascii
        $b2 = "/api/customer/com-pending" ascii
        $b3 = "/api/ws/reconnect-nonce" ascii
        $b4 = "instruct_ack" ascii
        $b5 = "voice_otp" ascii
        $b6 = "update_qrcode" ascii
        $b7 = "IP_API_LIST" ascii
        $c1 = "__SHOPYY_MODE__" ascii
    condition:
        filesize < 2MB and 2 of ($a*) and (3 of ($b*) or ($c1 and 1 of ($b*)))
}
