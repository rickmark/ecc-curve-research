# Chat exports

Raw conversation exports pulled on 2026-12-04 from claude.ai through the signed-in browser, plus
everything mechanically extractable from them: tool inputs (code run in the sandbox), tool
outputs, fenced code blocks, Claude Docs edit payloads, and a flat `transcript.md`.

| Folder | Source | Status |
| --- | --- | --- |
| `366f28cd-elliptic-curve-parameter-anomalies/` | https://claude.ai/chat/366f28cd-165c-4f21-8bc8-194493cb5787 ("Elliptic curve parameter anomalies", 129 messages, 11–12 Nov 2026) | Full raw JSON (`raw.json`) and extraction. |
| `17b910c0-hex-values-ieee-floats/` | https://claude.ai/chat/17b910c0-1677-46b7-bd6b-7f8ff2eeba10 ("Interpreting hex values as IEEE floats", 29 messages, 12 Nov 2026) | Raw JSON was read in the browser but Chrome refused a second automatic download, so no `raw.json`. The nine Python tool inputs were transcribed by hand from the JSON (see its `INDEX.md`). The text transcript is `../transcripts/hex-values-ieee-floats.txt`. |
| (not captured) | https://claude.ai/cowork/cse_01ETaRHWncVjAjefybTcigHZ | Redirects to chat `2dfadbef-c3b8-8ca4-86e5-c987b7cb5432` ("ECC private key recovery question"), which the standard conversation endpoint does not serve (404). The full text transcript is already in `../transcripts/ecc-private-key-recovery.txt`. The sandbox scripts it names (`scratchpad/fable/t1_scan.py` … `t5_seed.py`, `attacks.html`, `curve-shapes.html`, `*_demo.json`) were not recoverable from any local store; the published pages they produced are in `../artifacts/`. |

Extraction script: `extract_chat.py` (kept beside this file). Raw exports contain the account's
conversation metadata; `PRIVACY.md` at the repo root applies.
