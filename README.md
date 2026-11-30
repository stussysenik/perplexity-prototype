# Perplexity mock

One-file FastHTML prototype of a Perplexity-style answer surface, with Scandinavian design tokens and a mock answer protocol (DDIA-shaped: `AnswerRequested → SourcesResolved → Answer`).

## Run locally

```bash
python main.py
```

The server starts on `http://localhost:8080` (default; reload disabled).

Open the page in a browser, type a question in the composer, click **Ask**, and the answer, sources, and follow‑up chips appear via htmx without a full reload.

## Quick test (one‑liner)

```bash
cd /data/perplexity-prototype && python3 -c "
from starlette.testclient import TestClient
import main
with TestClient(main.app) as c:
    r = c.get('/')
    assert r.status_code == 200
    r2 = c.post('/search', data={'query': 'quantum computing'}, headers={'HX-Request': 'true'})
    assert r2.status_code == 200
    print('mock prototype OK')
"
"