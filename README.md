# Campus FAQ Router (STEM For Tomorrow 2026)

**Track:** Computer Science and Artificial Intelligence — educational support tooling for student STEM societies.

## Problem

University STEM societies (robotics, coding, data science) answer the same questions every term:
workshop sign-ups, lab safety, equipment loans, and mentoring escalations. Volunteer committees
lose hours in group chats, so new members give up before their first lab session.

## Solution

**Campus FAQ Router** is a lightweight FastAPI service that maps natural-language questions to
intents, returns vetted FAQ answers, and routes sensitive cases (welfare, accessibility) to the
right human queue. The keyword router demonstrates the control flow you would replace with
embeddings plus an LLM classifier — the API contract stays the same for web, mobile, or voice.

## Demo

```bash
cd /Users/efi/Hackathons/stem-for-tomorrow-2026
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8766
```

Open [http://127.0.0.1:8766](http://127.0.0.1:8766) or:

```bash
curl -s -X POST http://127.0.0.1:8766/api/ask \
  -H 'Content-Type: application/json' \
  -d '{"question":"Where is the robotics workshop?"}' | python3 -m json.tool
```

## Tests

```bash
source .venv/bin/activate
pytest -q
```

## Architecture

| Layer | Role |
|-------|------|
| `static/index.html` | Judge-friendly browser UI |
| `app/router.py` | Intent scoring (stub for ML classifier) |
| `app/faq_data.py` | STEM society FAQ corpus and escalation targets |
| `app/main.py` | FastAPI `/api/ask` and `/health` |

## Acknowledgments

Built for **STEM For Tomorrow 2026** (Global Innovation League). Core patterns reused from an
earlier December 2026 hackathon prototype; all submission materials were written for this event.

## License

MIT — see [LICENSE](LICENSE).

## Author

Aman Kumar Sah (`shahaman098`) — Brunel University London.