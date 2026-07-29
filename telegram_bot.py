from telegram import Bot
from config import BOT_TOKEN

bot = Bot(token=BOT_TOKEN)

async def send_message(chat_id: int, text: str):
    await bot.send_message(
        chat_id=chat_id,
        text=text
    )