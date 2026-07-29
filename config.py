from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

AIPIPE_TOKEN_KEY = os.getenv("AIPIPE_TOKEN")

OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")