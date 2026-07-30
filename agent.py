from __future__ import annotations

import json

import openai
from openai import AsyncOpenAI

from config import AIPIPE_TOKEN, MODEL, OPENAI_BASE_URL
from logger import log_event
from tools import analyze_dataset

if not AIPIPE_TOKEN:
    log_event("config_error", {"message": "AIPIPE_TOKEN is not set in environment"})

if OPENAI_BASE_URL:
    client = AsyncOpenAI(api_key=AIPIPE_TOKEN, base_url=OPENAI_BASE_URL)
else:
    client = AsyncOpenAI(api_key=AIPIPE_TOKEN)


SYSTEM_PROMPT = """
You are a professional data analyst.

Return only the answer object requested by the user.
Do not include a wrapper, log_url, markdown, code fences, or commentary.
Use prior turns for context when the message is multi-turn.
If a dataset URL is present, reason from the dataset summary included in the conversation.
""".strip()


def _latest_user_message(messages):
    for message in reversed(messages):
        if message.get("role") == "user":
            return message.get("content", "")
    return ""


def _conversation_text(messages):
    return "\n".join(message.get("content", "") for message in messages if message.get("content"))


async def ask_llm(messages):
    latest_user_message = _latest_user_message(messages)
    full_conversation_text = _conversation_text(messages)
    conversation = [{"role": "system", "content": SYSTEM_PROMPT}]

    if full_conversation_text:
        try:
            dataset_summary = analyze_dataset(full_conversation_text)
        except Exception as exc:
            log_event("dataset_summary_error", {"error": str(exc)})
            dataset_summary = None

        if dataset_summary:
            conversation.append(
                {
                    "role": "system",
                    "content": f"Dataset summary: {json.dumps(dataset_summary, ensure_ascii=False)}",
                }
            )

    conversation.extend(messages)

    try:
        response = await client.chat.completions.create(
            model=MODEL,
            messages=conversation,
            temperature=0,
        )

        return response.choices[0].message.content or "{}"

    except openai.AuthenticationError as e:
        log_event("llm_auth_error", {"error": str(e)})
        return "{\"error\": \"Authentication error: AIPIPE_TOKEN is invalid or expired. Please refresh the token and restart the app.\"}"

    except Exception as e:
        log_event("llm_error", {"error": str(e)})
        return json.dumps({"error": f"Error contacting LLM: {e}"})