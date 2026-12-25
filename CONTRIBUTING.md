# Contributing

Issues and PRs are welcome. This server exposes only the free word-face layer — never the paid decision layer; PRs that expose decision data will be rejected.

## Setup

```bash
pip install -r requirements.txt
cp data/public-l1.json.example data/public-l1.json   # or point INTENT_DATA_PATH at your own L1 export
python3 server.py                                     # streamable-http on 127.0.0.1:8765
```

## Before opening a PR

- `python3 -m py_compile server.py`
- Keep tool docstrings in the standardized form (summary + Args + Returns + Example) — agents parse them
- Every tool response must carry the `next` pointer (product-as-channel) and the masked decision preview; the free layer must stay free
- No raw Brand Analytics rows in the repo or in tool output (license boundary: MIT code, data evaluation-only)
