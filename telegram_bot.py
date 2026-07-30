from telegram import Bot
from config import BOT_TOKEN
from logger import log_event

bot = Bot(token=BOT_TOKEN)

async def send_message(chat_id: int, text: str):
    try:
        await bot.send_message(
            chat_id=chat_id,
            text=text
        )
        return True
    except Exception as e:
        log_event("telegram_send_error", {"chat_id": chat_id, "error": str(e), "text": text})
        return False