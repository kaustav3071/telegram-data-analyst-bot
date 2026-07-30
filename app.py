from fastapi import FastAPI, Request

from telegram_bot import send_message
from agent import ask_llm

app = FastAPI()

from memory import *

...

add_message(chat_id, "user", text)

history = get_messages(chat_id)


@app.get("/")
def home():
    return {"status": "Running"}


@app.post("/webhook")
async def webhook(request: Request):

    data = await request.json()

    if "message" not in data:
        return {"ok": True}

    chat_id = data["message"]["chat"]["id"]

    text = data["message"].get("text", "")

    answer = await ask_llm(text)

    await send_message(chat_id, answer)

    return {"ok": True}