# Tools

Only what is needed to reproduce the analysis.

| Script | Use |
|---|---|
| `capture_kit.py` | Loads a page once with a mobile profile (Playwright WebKit), lets the kit run and records the HAR, every WebSocket frame, console output and the plaintext passed to `crypto.subtle.encrypt`. Never clicks or types. Run it from the targeted country, in a disposable VM. |
| `har_extract.py` | Splits the WebSocket frames of a browser HAR into one JSON line per frame and saves `page_content` / `asset_content` payloads as files. Usage: `python har_extract.py capture.har out_dir` |
| `xor_text.py` | Decodes the on-canvas text of the kit's step scripts (`a9k2…js`), which store each string as an XOR-encoded array. Usage: `python xor_text.py a9k2c4a17d3f9n5q.js` |

Requirements: Python 3.10+; `pip install playwright && playwright install webkit` for `capture_kit.py` only.
