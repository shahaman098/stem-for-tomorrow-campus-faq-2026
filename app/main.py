"""Optional API. The web demo in docs/ runs the same model entirely in the browser."""
import json
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from app.model import decide

DOCS = Path(__file__).resolve().parent.parent / "docs"
MODEL = json.loads((DOCS / "model.json").read_text())
app = FastAPI(title="Campus FAQ Router", version="1.0.0")


class Ask(BaseModel):
    question: str = Field(min_length=1, max_length=500)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/ask")
def ask(body: Ask):
    result = decide(body.question, MODEL)
    return {**result, "answers": [MODEL["answers"][k] for k in result["intents"]]}


app.mount("/", StaticFiles(directory=DOCS, html=True), name="demo")
