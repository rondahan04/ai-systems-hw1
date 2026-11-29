import os
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
from context import EVALUATOR_SYSTEM_PROMPT

load_dotenv(override=True)

ANTHROPIC_BASE_URL = "https://api.anthropic.com/v1/"
CRITIC_MODEL = "claude-opus-5-5"

# A placeholder keeps the app starting without a key.
# A real call without a key fails with an auth error, which loop.py records as technical_error.
anthropic = OpenAI(api_key=os.getenv("ANTHROPIC_API_KEY") or "missing-key", base_url=ANTHROPIC_BASE_URL)


class Evaluation(BaseModel):
    is_acceptable: bool
    feedback: str


def evaluator_user_prompt(reply, message, history):
    conversation = ""
    for h in history:
        conversation += f"{h['role']}: {h['content']}\n"
    if conversation == "":
        conversation = "(no previous messages)"

    user_prompt = f"Here's the conversation between the User and the Agent: \n\n{conversation}\n\n"
    user_prompt += f"Here's the latest message from the User: \n\n{message}\n\n"
    user_prompt += f"Here's the latest response from the Agent: \n\n{reply}\n\n"
    user_prompt += "Please evaluate the response, replying with whether it is acceptable and your feedback."
    return user_prompt


def evaluate(reply, message, history) -> Evaluation:
    messages = [{"role": "system", "content": EVALUATOR_SYSTEM_PROMPT}] + [{"role": "user", "content": evaluator_user_prompt(reply, message, history)}]
    response = anthropic.chat.completions.parse(model=CRITIC_MODEL, messages=messages, response_format=Evaluation)
    evaluation = response.choices[0].message.parsed
    # Output that could not be parsed into Evaluation is a technical error - never an approval
    if evaluation is None:
        raise ValueError("The evaluator output could not be parsed into Evaluation")
    return evaluation
