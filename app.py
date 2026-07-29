from fastapi import FastAPI, Request
from telegram_bot import send_message

app = FastAPI()


@app.get("/")
def home():
    return {
        "status": "Bot Running"
    }


@app.post("/webhook")
async def telegram_webhook(request: Request):

    data = await request.json()

    print(data)

    if "message" not in data:
        return {"ok": True}

    chat_id = data["message"]["chat"]["id"]

    text = data["message"].get("text", "")

    await send_message(
        chat_id,
        f"You said:\n{text}"
    )

    return {"ok": True}