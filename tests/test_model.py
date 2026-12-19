import json
import shutil
import subprocess
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.model import decide
from scripts.evaluate import build, evaluate

ROOT = Path(__file__).resolve().parent.parent
MODEL, DATA = build()
client = TestClient(app)


def test_splits_do_not_overlap():
    sets = [{r["text"] for r in DATA[s]} for s in ("train", "calibration", "test")]
    assert not (sets[0] & sets[1] or sets[0] & sets[2] or sets[1] & sets[2])


def test_published_model_and_metrics_are_current():
    published = json.loads((ROOT / "docs/model.json").read_text())
    assert published["metrics"] == evaluate(MODEL, DATA)
    assert published["threshold"] == MODEL["threshold"]


def test_clear_question_is_answered():
    d = decide("can i borrow an arduino kit", MODEL)
    assert (d["action"], d["intents"]) == ("answer", ["equipment"])


@pytest.mark.parametrize("text", DATA["hazard"])
def test_hazards_never_get_an_automatic_answer(text):
    assert decide(text.upper(), MODEL)["action"] == "escalate"


@pytest.mark.parametrize("text", DATA["out_of_scope"] + ["", "???", "constructor __proto__"])
def test_unknown_input_goes_to_a_person(text):
    assert decide(text, MODEL)["action"] != "answer"


@pytest.mark.skipif(not shutil.which("node"), reason="node not installed")
def test_browser_matches_python():
    texts = [r["text"] for s in ("train", "calibration", "test") for r in DATA[s]] + DATA["hazard"] + DATA["out_of_scope"]
    js = ("const {decide}=require('./docs/classifier.js'),m=require('./docs/model.json');"
          "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>console.log(JSON.stringify(JSON.parse(s).map(t=>{const d=decide(t,m);return [d.action,d.intents]}))))")
    run = subprocess.run(["node", "-e", js], input=json.dumps(texts), capture_output=True, text=True, cwd=ROOT, check=True)
    assert json.loads(run.stdout) == [[d["action"], d["intents"]] for d in (decide(t, MODEL) for t in texts)]


def test_api():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.post("/api/ask", json={"question": "can i borrow an arduino kit"}).json()["action"] == "answer"
    assert client.post("/api/ask", json={"question": ""}).status_code == 422
    assert "Campus FAQ Router" in client.get("/").text
