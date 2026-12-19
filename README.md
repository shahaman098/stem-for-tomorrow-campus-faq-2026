# Campus FAQ Router

**A help desk for student STEM societies that knows when not to answer.**

[Try the live demo](https://shahaman098.github.io/stem-for-tomorrow-campus-faq-2026/) · STEM For Tomorrow 2026 · Computer Science & AI track

Volunteers answer the same questions every week: kit loans, inductions, room bookings. A chatbot can help, but a confident wrong answer about a swelling battery or a solvent is dangerous. This router makes one of four decisions:

| Decision | When |
|---|---|
| **Answer** | Exactly one topic clears the confidence cut-off |
| **Clarify** | Two or three topics clear it, so it asks |
| **Pass to a person** | Nothing clears it, so it does not guess |
| **Escalate** | A safety rule matches. This runs before the classifier |

## How it works

1. Each question becomes words plus 4-letter fragments, so plurals and typos still overlap.
2. TF-IDF weighting and cosine similarity compare it with the average direction (centroid) of each topic.
3. **Split conformal calibration** sets the cut-off from questions kept out of training, instead of picking a number by hand.
4. Every score, the cut-off and the matching words are shown to the user.

The classifier is written from scratch with the Python standard library. The web demo runs the same model in JavaScript, so questions stay on the device and it needs no API key or server. A test checks that both versions make identical decisions.

## Results

| Check | Result |
|---|---|
| Top topic correct on unseen questions | 33 of 35 |
| Direct answers that were correct | 20 of 20 |
| Passed to a person instead of guessing | 15 of 35 |
| Off-topic questions not answered | 10 of 10 |
| Hazard messages escalated | 10 of 10 |

Reproduce with `python3 scripts/evaluate.py`.

## Limits

- **It is more cautious than designed.** The calibration target was to keep the right topic 90% of the time. On the test set it kept 20 of 35 (57%). The test questions are worded less like the training set than the calibration questions are, which breaks the assumption conformal prediction relies on. We left the test result as it was instead of tuning on it.
- All questions are a small sample written for this project, not real student messages.
- The hazard rules and hazard examples were written together, so that row is a regression check, not proof of real-world safety. The rules will miss some wordings.
- English only. Answers are example content for a fictional society.

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn app.main:app --port 8766
```

Then open http://127.0.0.1:8766.

## Acknowledgments

The idea and first keyword prototype were adapted from our own earlier December 2026 hackathon project. The classifier, evaluation, web demo and tests were rebuilt for STEM For Tomorrow 2026. AI coding assistants (Cursor and Claude Code) were used for code, sample questions and documentation. Built with Python, FastAPI and plain JavaScript.

## License

MIT. By Aman Kumar Sah, Brunel University London.
