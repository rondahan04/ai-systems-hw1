import os
from openai import OpenAI
from dotenv import load_dotenv
from context import ACTOR_SYSTEM_PROMPT

load_dotenv(override=True)

# Claude through its OpenAI compatible URL (like the anthropic client in week 1, lab 2)
ANTHROPIC_BASE_URL = "https://api.anthropic.com/v1/"
ACTOR_MODEL = "claude-sonnet-5-5"

# A placeholder keeps the app starting without a key.
# A real call without a key fails with an auth error, which loop.py records as technical_error.
anthropic = OpenAI(api_key=os.getenv("ANTHROPIC_API_KEY") or "missing-key", base_url=ANTHROPIC_BASE_URL)


def generate(message, history):
    messages = [{"role": "system", "content": ACTOR_SYSTEM_PROMPT}] + history + [{"role": "user", "content": message}]
    response = anthropic.chat.completions.create(model=ACTOR_MODEL, messages=messages)
    return response.choices[0].message.content


def rerun(reply, message, history, feedback):
    updated_system_prompt = ACTOR_SYSTEM_PROMPT + "\n\n## Previous answer rejected\nYou just tried to reply, but the quality control rejected your reply\n"
    updated_system_prompt += f"## Your attempted answer:\n{reply}\n\n"
    updated_system_prompt += f"## Reason for rejection:\n{feedback}\n\n"
    updated_system_prompt += "Write a corrected answer that fixes exactly these problems."
    messages = [{"role": "system", "content": updated_system_prompt}] + history + [{"role": "user", "content": message}]
    response = anthropic.chat.completions.create(model=ACTOR_MODEL, messages=messages)
    return response.choices[0].message.content
