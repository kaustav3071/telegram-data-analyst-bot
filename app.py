from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse

from agent import ask_llm
from logger import LOG_FILE, log_event
from memory import add_message, get_messages
from telegram_bot import send_message

app = FastAPI()

MAX_HISTORY_MESSAGES = 12


def build_log_url(request: Request) -> str:
    return f"{str(request.base_url).rstrip('/')}/run.jsonl"


def _extract_json_text(raw_text: str) -> str:
    text = raw_text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.startswith("json"):
            text = text[4:].strip()

    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1 and end > start:
        return text[start : end + 1]
    return text


def normalize_final_payload(model_text: str, log_url: str) -> dict:
    payload: dict | None = None

    try:
        parsed = json.loads(_extract_json_text(model_text))
        if isinstance(parsed, dict) and "answer" in parsed:
            payload = {"answer": parsed["answer"]}
        elif isinstance(parsed, dict):
            payload = {"answer": parsed}
        else:
            payload = {"answer": parsed}
    except Exception:
        payload = {"answer": model_text.strip()}

    payload["log_url"] = log_url
    return payload


@app.get("/")
def home():
    return {"status": "Running"}


@app.get("/run.jsonl")
def run_log():
    if not Path(LOG_FILE).exists():
        return PlainTextResponse("", media_type="application/jsonl")

    return PlainTextResponse(Path(LOG_FILE).read_text(encoding="utf-8"), media_type="application/jsonl")


@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()

    message = data.get("message")
    if not message:
        return {"ok": True}

    chat_id = message["chat"]["id"]
    text = message.get("text") or message.get("caption") or ""

    if not text.strip():
        return {"ok": True}

    add_message(chat_id, "user", text)
    history = get_messages(chat_id)[-MAX_HISTORY_MESSAGES:]

    log_url = build_log_url(request)
    log_event("incoming_message", {"chat_id": chat_id, "text": text, "log_url": log_url})

    model_text = await ask_llm(history)
    payload = normalize_final_payload(model_text, log_url)

    add_message(chat_id, "assistant", json.dumps(payload["answer"], ensure_ascii=False, separators=(",", ":")))
    log_event("outgoing_message", {"chat_id": chat_id, "payload": payload})

    await send_message(chat_id, json.dumps(payload, ensure_ascii=False, separators=(",", ":")))

    return {"ok": True}