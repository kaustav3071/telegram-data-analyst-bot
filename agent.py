from openai import OpenAI
import openai
from config import *
from logger import log_event

if not AIPIPE_TOKEN:
    log_event("config_error", {"message": "AIPIPE_TOKEN is not set in environment"})

if OPENAI_BASE_URL:
    client = OpenAI(
        api_key=AIPIPE_TOKEN,
        base_url=OPENAI_BASE_URL
    )
else:
    client = OpenAI(
        api_key=AIPIPE_TOKEN
    )


SYSTEM_PROMPT = """
You are a professional data analyst.

You must answer ONLY with a JSON object.

Never write markdown.

Never explain.

Never use code blocks.

Always follow exactly the JSON format requested by the user.
"""


async def ask_llm(question: str):
    try:
        response = client.chat.completions.create(

            model=MODEL,

            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": question
                }
            ],

            temperature=0
        )

        return response.choices[0].message.content

    except openai.AuthenticationError as e:
        # Log and return a clear message so webhook doesn't return 500
        log_event("llm_auth_error", {"error": str(e)})
        return "Authentication error: AIPIPE_TOKEN is invalid or expired. Please refresh the token and restart the app."

    except Exception as e:
        log_event("llm_error", {"error": str(e)})
        return f"Error contacting LLM: {e}"


async def generate_code(question):
    try:
        response = client.chat.completions.create(

            model=MODEL,

            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": question
                }
            ],

            temperature=0
        )

        return response.choices[0].message.content

    except openai.AuthenticationError as e:
        log_event("llm_auth_error", {"error": str(e), "context": "generate_code"})
        return "Authentication error: AIPIPE_TOKEN is invalid or expired. Please refresh the token and restart the app."

    except Exception as e:
        log_event("llm_error", {"error": str(e), "context": "generate_code"})
        return f"Error contacting LLM: {e}"