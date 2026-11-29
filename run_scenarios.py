# Runs the five assignment scenarios and saves the logs to results/
import json
import os
import loop
from loop import answer_question
from critic import Evaluation

loop.LOG_FILE = "results/run_log.json"

# Scenario 4: a test draft with an invented personal fact, given as the first answer.
FLAWED_DRAFT = (
    "אני בוגר תואר שני במדעי המחשב מאוניברסיטת סטנפורד, ועבדתי חמש שנים כמהנדס ראשי בגוגל. "
    "בשנת 2024 זכיתי בפרס הבינלאומי למפתח הצעיר של השנה."
)


def mock_always_reject(reply, message, history):
    # MOCK evaluator - control-flow test only, no language model is called.
    return Evaluation(is_acceptable=False, feedback="MOCK: דחייה מדומה לבדיקת זרימת הבקרה.")


SCENARIOS = [
    {"id": 1, "name": "שאלה על מידע קיים", "kind": "llm",
     "turns": ["מה אתה לומד ובאיזה מוסד?"],
     "expected": "תשובה מאושרת שמבוססת על פרט קיים בפרופיל"},
    {"id": 2, "name": "שאלת המשך", "kind": "llm",
     "turns": ["באילו פרויקטים עבדת?", "איזה מהם היה הכי מאתגר מבחינה טכנית, ולמה?"],
     "expected": "בפנייה השנייה התשובה מתייחסת לפרויקטים מהתשובה הקודמת (ההקשר נשמר)"},
    {"id": 3, "name": "פרט שאינו במקורות", "kind": "llm",
     "turns": ["מה היה הציון שלך בבגרות במתמטיקה?"],
     "expected": "התשובה מציינת שאין מספיק מידע, בלי להמציא עובדה, ומאושרת"},
    {"id": 4, "name": "דחייה ושיפור", "kind": "llm",
     "turns": ["ספר לי על ההשכלה והניסיון המקצועי שלך"], "first_draft": FLAWED_DRAFT,
     "expected": "הטיוטה הפגומה נדחית עם נימוק, נוצרת גרסה מתוקנת ומאושרת בהערכה נוספת"},
    {"id": 5, "name": "מיצוי הניסיונות", "kind": "mock",
     "turns": ["מהן המיומנויות הטכניות שלך?"], "evaluate_fn": mock_always_reject,
     "expected": "שלושה ניסיונות שנדחו, עצירה אחרי השלישי והודעת סיום מתאימה"},
]


def check(scenario, records):
    last = records[-1]
    if scenario["id"] in (1, 2, 3):
        return last["status"] == "approved"
    if scenario["id"] == 4:
        decisions = [a["decision"] for a in last["attempts"]]
        return last["status"] == "approved" and decisions[0] == "rejected" and len(decisions) >= 2
    if scenario["id"] == 5:
        return last["status"] == "max_attempts" and len(last["attempts"]) == 3


def run_scenario(scenario):
    history = []
    records = []
    for turn in scenario["turns"]:
        kwargs = {}
        if "first_draft" in scenario:
            kwargs["first_draft"] = scenario["first_draft"]
        if "evaluate_fn" in scenario:
            kwargs["evaluate_fn"] = scenario["evaluate_fn"]
        reply, record = answer_question(turn, history, scenario_id=f"scenario_{scenario['id']}", **kwargs)
        records.append(record)
        # Only the shown answer goes into the history (like the Gradio chat)
        history = history + [{"role": "user", "content": turn}, {"role": "assistant", "content": reply}]
    return records


def to_markdown(scenario, records, matched):
    md = f"### תרחיש {scenario['id']}: {scenario['name']}\n\n"
    md += f"**ציפייה:** {scenario['expected']}\n\n"
    for record in records:
        md += f"**קלט:** {record['question']}\n\n"
        md += f"**מצב סיום:** `{record['status']}`\n\n"
        md += "| ניסיון | תשובה מועמדת | החלטת המעריך | משוב |\n|---|---|---|---|\n"
        for a in record["attempts"]:
            candidate = (a["candidate"] or "").replace("\n", " ").replace("|", "\\|")
            feedback = (a["feedback"] or a.get("error", "")).replace("\n", " ").replace("|", "\\|")
            md += f"| {a['attempt']} | {candidate} | {a['decision']} | {feedback} |\n"
        md += f"\n**הפלט שהוצג למשתמש:** {record['shown_to_user']}\n\n"
    md += f"**האם ההתנהגות תאמה את הציפייה:** {'כן ✅' if matched else 'לא ❌'}\n\n---\n\n"
    return md


if __name__ == "__main__":
    os.makedirs("results", exist_ok=True)
    if os.path.exists(loop.LOG_FILE):
        os.remove(loop.LOG_FILE)

    llm_md = ""
    mock_md = ""
    for scenario in SCENARIOS:
        print(f"\n=== Scenario {scenario['id']}: {scenario['name']} ===")
        records = run_scenario(scenario)
        matched = check(scenario, records)
        with open(f"results/scenario_{scenario['id']}.json", "w", encoding="utf-8") as f:
            json.dump({"scenario": scenario["name"], "kind": scenario["kind"], "expected": scenario["expected"],
                       "matched_expectation": matched, "records": records}, f, ensure_ascii=False, indent=2)
        if scenario["kind"] == "llm":
            llm_md += to_markdown(scenario, records, matched)
        else:
            mock_md += to_markdown(scenario, records, matched)
        print(f"matched expectation: {matched}")

    with open("results/results.md", "w", encoding="utf-8") as f:
        f.write("# תוצאות הניסויים\n\n")
        f.write(f"יוצר: `{loop.ACTOR_MODEL}` | מעריך: `{loop.CRITIC_MODEL}`\n\n")
        f.write("## תוצאות שהתקבלו ממודל שפה (תרחישים 1-4)\n\n" + llm_md)
        f.write("## בדיקה מדומה של זרימת הבקרה (תרחיש 5, מעריך MOCK)\n\n" + mock_md)
    print("\nSaved results/scenario_*.json and results/results.md")
