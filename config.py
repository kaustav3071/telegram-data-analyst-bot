from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

# AIPIPE token (environment variable name: AIPIPE_TOKEN)
AIPIPE_TOKEN = os.getenv("AIPIPE_TOKEN")

OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")


# Model to use for LLM requests
MODEL = os.getenv("MODEL")