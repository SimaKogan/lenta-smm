![CI](https://github.com/SimaKogan/lenta-smm/actions/workflows/ci.yml/badge.svg)

**Live demo:** https://lenta-smm.onrender.com (free tier, may take about a minute to wake up)
# Lenta: autonomous SMM studio

Replaces a social media agency for a small business. Describe the business once; the studio plans the
content, writes the posts, generates the images, publishes to Instagram and Facebook on schedule, and
answers incoming messages with a bot grounded in the business's own data.

```
brand profile ─► Gemini (posts, captions, hashtags) ─► Imagen (images, JPEG) ─► schedule
                                                                      │
                  Meta Graph API: Instagram media + media_publish, Facebook Page photos ◄─┘
direct messages ─► webhook (HMAC-verified) ─► RAG over brand knowledge ─► reply, or hand off to a manager
```

## Run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
uvicorn app.main:app --reload     # http://localhost:8000
```
Defaults are a safe offline demo (`PROVIDER=local`, `PUBLISH_MODE=dry-run`). For real Gemini/Imagen content and real
publishing, see [docs/SMM.md](docs/SMM.md).

## Design decisions
- **Autopilot loop.** With `AUTOPILOT=true` it plans a new week when the queue is empty and publishes what is due.
- **Safe by default.** Dry-run publisher, optional manual approval, failures are recorded per post and never stop the queue.
- **Grounded lead bot.** Answers come only from the business knowledge base; anything else is handed to a human instead of invented.
- **Tested without Meta.** The Graph API call sequence is verified with a mocked HTTP transport.

Built on the RAG core from [rag-atlas](https://github.com/SimaKogan/rag-atlas).
