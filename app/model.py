"""Nearest-centroid text classifier with split conformal abstention. Standard library only."""
from __future__ import annotations

import math
import re
from collections import Counter, defaultdict

STOP = set("a an the i we my our me is are am be do does did to of for in on at it this that there "
           "and or if with can could will would how what when where who which you your have has get".split())

# Checked before the classifier. Deliberately broad: a false alarm costs a minute, a miss can cost far more.
HAZARDS = [
    r"\b(smoke|smoking|flames?|explod\w*|explosion)\b",
    r"\b(on|caught|catching) fire\b",
    r"\b(electric\w* shock|electrocut\w*|shocked)\b",
    r"\b(swelling|swollen|leaking|hissing)\b",
    r"\b(spill\w*|spilt|smell gas|gas leak)\b",
    r"\b(burned|burnt|bleeding|injur\w*|faint\w*|unconscious|collapsed)\b",
    r"\b(harass\w*|assault\w*|threaten\w*|unsafe|not feel safe|not safe|hurt myself)\b",
]


def features(text: str) -> set[str]:
    """Words plus 4-letter fragments, so plurals, inflections and typos still overlap."""
    out: set[str] = set()
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w in STOP:
            continue
        out.add("w:" + w)
        padded = f"#{w}#"
        out.update("c:" + padded[i:i + 4] for i in range(len(padded) - 3))
    return out


def vectorise(text: str, idf: dict[str, float]) -> dict[str, float]:
    # Unknown features keep a high weight, so unfamiliar wording lowers every score.
    unknown = idf["__unknown__"]
    v = {f: idf.get(f, unknown) for f in features(text)}
    norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
    return {f: x / norm for f, x in v.items()}


def train(rows: list[dict]) -> dict:
    df = Counter(f for r in rows for f in features(r["text"]))
    n = len(rows)
    idf = {f: math.log((1 + n) / (1 + c)) + 1 for f, c in df.items()}
    idf["__unknown__"] = math.log(1 + n) + 1
    sums: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))
    for r in rows:
        for f, x in vectorise(r["text"], idf).items():
            sums[r["intent"]][f] += x
    centroids = {}
    for k, v in sums.items():
        norm = math.sqrt(sum(x * x for x in v.values()))
        centroids[k] = {f: x / norm for f, x in v.items()}
    return {"idf": idf, "centroids": centroids}


def scores(text: str, model: dict) -> dict[str, float]:
    v = vectorise(text, model["idf"])
    return {k: sum(x * c.get(f, 0.0) for f, x in v.items()) for k, c in model["centroids"].items()}


def calibrate(rows: list[dict], model: dict, alpha: float) -> float:
    """Split conformal: the score that at least 1 - alpha of true labels should reach."""
    true = sorted(scores(r["text"], model)[r["intent"]] for r in rows)
    k = math.floor(alpha * (len(true) + 1))
    return true[k - 1] if k >= 1 else 0.0


def decide(text: str, model: dict) -> dict:
    s = scores(text, model)
    ranked = sorted(s, key=lambda k: -s[k])
    words = [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]
    result = {"scores": {k: round(s[k], 4) for k in ranked}, "threshold": model["threshold"],
              "evidence": [w for w in words if "w:" + w in model["centroids"][ranked[0]]]}
    if any(re.search(p, text.lower()) for p in model["hazards"]):
        return {**result, "action": "escalate", "intents": []}
    keep = [k for k in ranked if s[k] >= model["threshold"]]
    action = "answer" if len(keep) == 1 else "clarify" if 2 <= len(keep) <= 3 else "human"
    return {**result, "action": action, "intents": keep if action != "human" else []}
