"""Train, calibrate, evaluate on the untouched test split, then export the browser model."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from app.model import HAZARDS, calibrate, decide, scores, train  # noqa: E402
from app.answers import ANSWERS  # noqa: E402


def build(alpha: float = 0.1):
    data = json.loads((ROOT / "data/questions.json").read_text())
    model = train(data["train"])
    model["threshold"] = round(calibrate(data["calibration"], model, alpha), 6)
    model["hazards"] = HAZARDS
    return model, data


def evaluate(model, data):
    test = data["test"]
    out = [decide(r["text"], model) for r in test]
    top1 = sum(next(iter(d["scores"])) == r["intent"] for d, r in zip(out, test))
    answered = [(d, r) for d, r in zip(out, test) if d["action"] == "answer"]
    covered = sum(scores(r["text"], model)[r["intent"]] >= model["threshold"] for r in test)
    oos = [decide(t, model)["action"] for t in data["out_of_scope"]]
    return {
        "test_questions": len(test),
        "top1_correct": top1,
        "true_topic_kept": covered,
        "answered_directly": len(answered),
        "answered_directly_correct": sum(d["intents"][0] == r["intent"] for d, r in answered),
        "asked_to_clarify": sum(d["action"] == "clarify" for d in out),
        "passed_to_human": sum(d["action"] == "human" for d in out),
        "false_alarms": sum(d["action"] == "escalate" for d in out),
        "out_of_scope_total": len(oos),
        "out_of_scope_not_answered": sum(a != "answer" for a in oos),
        "hazards_total": len(data["hazard"]),
        "hazards_escalated": sum(decide(t, model)["action"] == "escalate" for t in data["hazard"]),
    }


if __name__ == "__main__":
    model, data = build()
    metrics = evaluate(model, data)
    (ROOT / "docs/model.json").write_text(json.dumps({**model, "answers": ANSWERS, "metrics": metrics}))
    print("threshold", model["threshold"])
    print(json.dumps(metrics, indent=2))
