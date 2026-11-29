import json
import os
from datetime import datetime
from actor import generate, rerun, ACTOR_MODEL
from critic import evaluate, CRITIC_MODEL

MAX_ATTEMPTS = 3
LOG_FILE = "logs/run_log.json"

MAX_ATTEMPTS_MESSAGE = "לא התקבלה תשובה מאושרת במסגרת מגבלת שלושת הניסיונות. אפשר לנסח את השאלה מחדש."
TECHNICAL_ERROR_MESSAGE = "אירעה שגיאה טכנית בעיבוד השאלה, ולכן לא הוצגה תשובה. הפרטים נשמרו ביומן הבדיקה."


def save_to_log(record):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    records = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            records = json.load(f)
    records.append(record)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)


def finish(record, status, shown_to_user):
    record["status"] = status
    record["shown_to_user"] = shown_to_user
    save_to_log(record)
    return shown_to_user, record


def answer_question(message, history, scenario_id="chat", first_draft=None, evaluate_fn=evaluate):
    # first_draft injects a flawed draft (scenario 4), evaluate_fn can be a mock evaluator (scenario 5)
    record = {
        "scenario_id": scenario_id,
        "time": datetime.now().isoformat(timespec="seconds"),
        "question": message,
        "actor_model": ACTOR_MODEL,
        "critic_model": CRITIC_MODEL if evaluate_fn == evaluate else "MOCK evaluator (control-flow test)",
        "status": None,
        "attempts": [],
        "shown_to_user": None,
    }

    reply = None
    feedback = None

    for attempt in range(1, MAX_ATTEMPTS + 1):
        step = {"attempt": attempt, "candidate": None, "decision": None, "feedback": None}
        record["attempts"].append(step)

        try:
            # 1. Actor: a first draft, or a corrected draft that gets the rejected reply and the feedback
            if attempt == 1 and first_draft is not None:
                reply = first_draft
                step["note"] = "injected test draft (scenario 4)"
            elif attempt == 1:
                reply = generate(message, history)
            else:
                reply = rerun(reply, message, history, feedback)
            step["candidate"] = reply
            if not reply:
                raise ValueError("The actor returned an empty answer")

            # 2. Critic: structured output, validated against Evaluation
            evaluation = evaluate_fn(reply, message, history)
        except Exception as e:
            # 6. Technical error: the evaluation was not completed, so there is no content decision
            step["decision"] = "evaluation_not_completed"
            step["error"] = str(e)
            print(f"[{scenario_id}] attempt {attempt}: technical error - {e}")
            return finish(record, "technical_error", TECHNICAL_ERROR_MESSAGE)

        step["decision"] = "approved" if evaluation.is_acceptable else "rejected"
        step["feedback"] = evaluation.feedback
        print(f"[{scenario_id}] attempt {attempt}: {step['decision']} - {evaluation.feedback}")

        # 3. Approved: show the reply and finish this question
        if evaluation.is_acceptable:
            return finish(record, "approved", reply)

        # 4. Rejected: keep the feedback for the next attempt
        feedback = evaluation.feedback

    # 5. All attempts were rejected
    return finish(record, "max_attempts", MAX_ATTEMPTS_MESSAGE)
