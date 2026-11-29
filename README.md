# מטלה 1 - צ׳אט אישי עם מעריך תשובות ולולאת שיפור

מערכות בינה מלאכותית: ארכיטקטורה והנדסה, ד"ר פאול אברהמי (הרצאה 2, שקפים 19-21).

**מגישים:** Ron Dahan, Ofri Vaknin, Daniel Daskal

**הערה על היסטוריית הגרסאות:** מחקנו את כל הקומיטים הקודמים והשארנו קומיט אחד (`final submission`), כדי לא לחשוף את כתובת האימייל של רון. הכתובת הופיעה בגרסאות קודמות של `me/linkedin.pdf` ו-`me/linkedin.txt`. בקבצים הנוכחיים היא הוחלפה בכתובת לדוגמה (`ron.dahan@example.com`).

צ׳אט Gradio בעברית שמייצג את רון דהן על בסיס פרופיל LinkedIn וסיכום אישי.
לכל שאלה: **Actor** (יוצר) מפיק טיוטה, **Critic** (מעריך) מחזיר `Evaluation` מובנה שעובר אימות Pydantic,
ותשובה שנדחתה חוזרת ליוצר עם המשוב. לכל היותר 3 ניסיונות לשאלה.

## מודלים והגדרות

| תפקיד | מודל | קריאה |
|---|---|---|
| Actor | `claude-sonnet-5-5` | `anthropic.chat.completions.create(model=ACTOR_MODEL, messages=...)` |
| Critic | `claude-opus-5-5` | `anthropic.chat.completions.parse(model=CRITIC_MODEL, messages=..., response_format=Evaluation)` |

לכל תפקיד מודל משלו, קריאה נפרדת והנחיות נפרדות (כמו בשקף 20, שבו המעריך הוא מודל אחר). אפשר להחליף מודל דרך הקבועים `ACTOR_MODEL` ב-`actor.py` ו-`CRITIC_MODEL` ב-`critic.py`.

**הערה על הספק:** הקוד כתוב עם חבילת `openai`, כמו בדוגמאות הקורס. מפתח הגישה שלנו הוא של Claude, ולכן הלקוח נוצר
עם הכתובת התואמת ל-OpenAI של Anthropic, בדיוק כמו `anthropic = OpenAI(api_key=..., base_url=ANTHROPIC_BASE_URL)` במעבדה 2 של שבוע 1.
המבנה לפי דוגמת `1_foundations/twin` (שקף 17): `context.py` בונה את ה-System Prompt, `app.py` מריץ את Gradio, `styles.py` לעיצוב,
ותבנית `evaluate()` / `rerun()` עם `class Evaluation(BaseModel)`.

## מבנה הקבצים

| קובץ | אחריות |
|---|---|
| `me/linkedin.pdf` | ייצוא הפרופיל מ-LinkedIn (Resources ← Save to PDF) |
| `extract_linkedin.py` | ממיר את `me/linkedin.pdf` ל-`me/linkedin.txt` עם `PdfReader`, כמו במעבדה 3 של שבוע 1 |
| `me/linkedin.txt`, `me/summary.txt` | מקורות הרקע: הטקסט שהופק מפרופיל ה-LinkedIn, וסיכום אישי של כחצי עמוד |
| `context.py` | טעינת המקורות, `ACTOR_SYSTEM_PROMPT`, `EVALUATOR_SYSTEM_PROMPT` |
| `actor.py` | היוצר: `generate()` לטיוטה ראשונה, `rerun()` לתיקון עם התשובה שנדחתה והמשוב |
| `critic.py` | המעריך: מודל `Evaluation`, `evaluator_user_prompt()`, `evaluate()` |
| `loop.py` | `answer_question()`: לולאת יצירה, הערכה ותיקון, ויומן ביצוע |
| `app.py` | ממשק Gradio: השיחה ויומן בדיקה נפרד |
| `styles.py` | דוגמאות שאלה ועיצוב Gradio (מבוסס על `twin/styles.py` מהקורס, עם תמיכה בעברית מימין לשמאל) |
| `run_scenarios.py` | הרצת חמשת התרחישים ושמירת התוצאות ב-`results/` |
| `docs/architecture-flow.svg`, `docs/architecture-sequence.svg` | תרשימי הארכיטקטורה: זרימת שאלה וסדר הקריאות (מופיעים גם למטה) |
| `results/` | יומני התרחישים, `results.md` וצילומי מסך |
| `report/` | הדוח הקצר |

## התקנה והרצה

דרישות: **Python 3.12**.

```bash
cd ai-systems-hw1
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

(או עם uv: `uv venv --python 3.12 && uv pip install -r requirements.txt`)

הגדרת הסביבה: מעתיקים את קובץ הדוגמה ומכניסים מפתח Anthropic. הקובץ `.env` לא נשמר ב-git.

```bash
cp .env.example .env
# ערכו את .env:  ANTHROPIC_API_KEY=<המפתח שלכם>
```

(אופציונלי) יצירה מחדש של `me/linkedin.txt` מתוך ה-PDF של LinkedIn. הקובץ כבר נמצא בריפו, אז צריך את זה רק אם מחליפים את הפרופיל:

```bash
python extract_linkedin.py
```

הפעלת הצ׳אט (מתוך תיקיית הפרויקט, כי הקבצים ב-`me/` נטענים בנתיב יחסי):

```bash
python app.py
```

נפתח דפדפן בכתובת שמודפסת במסוף (בדרך כלל `http://127.0.0.1:7860`). השיחה מציגה רק את השאלות ואת התשובות הסופיות.
הטיוטות, החלטות המעריך והמשוב של השאלה האחרונה מוצגים בחלונית "יומן בדיקה", וכל השאלות נשמרות ב-`logs/run_log.json`.

הרצת הבדיקות (חמשת התרחישים מול המודל, התוצאות נשמרות ב-`results/`):

```bash
python run_scenarios.py
```

## תרשים הארכיטקטורה

### זרימת שאלה: מהמשתמש ועד התשובה

![זרימת שאלה במערכת](docs/architecture-flow.svg)

השאלה עוברת מ-Gradio ללולאה ב-`loop.py`. היוצר מפיק טיוטה, והמעריך מחזיר `Evaluation` שעבר אימות Pydantic.
טיוטה שנדחתה חוזרת ליוצר יחד עם המשוב, עד 3 ניסיונות. שלוש נקודות היציאה מתכנסות ל-`finish()`,
שכותב את הרשומה ליומן ומחזיר את התשובה למשתמש. רק התשובה שהוצגה נכנסת להיסטוריה של השאלה הבאה.

### סדר הקריאות בשאלה אחת

![סדר הקריאות בין הרכיבים](docs/architecture-sequence.svg)

חץ מלא הוא קריאה לפונקציה, וחץ מקווקו הוא ערך שחוזר. המסגרת מסמנת את הלולאה: אחרי דחייה `rerun()` מקבל את המשוב,
והטיוטה החדשה נשלחת שוב להערכה.

## יומן הביצוע

כל שאלה נשמרת כרשומה עם `scenario_id`, `question`, `status` ורשימת `attempts`.
`status` הוא אחד מ: `approved` (אושרה), `max_attempts` (מיצוי 3 ניסיונות) או `technical_error` (שגיאה טכנית).
בכל ניסיון נשמרים `attempt`, `candidate`, `decision` (`approved` / `rejected`) ו-`feedback`.
בשגיאה טכנית `decision` הוא `evaluation_not_completed` ונשמר שדה `error`, כלומר לא נרשמת החלטת תוכן שלא התקבלה.
