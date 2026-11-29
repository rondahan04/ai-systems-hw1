# תוצאות הניסויים

יוצר: `claude-sonnet-5-5` | מעריך: `claude-opus-5-5`

## תוצאות שהתקבלו ממודל שפה (תרחישים 1-4)

### תרחיש 1: שאלה על מידע קיים

**ציפייה:** תשובה מאושרת שמבוססת על פרט קיים בפרופיל

**קלט:** מה אתה לומד ובאיזה מוסד?

**מצב סיום:** `approved`

| ניסיון | תשובה מועמדת | החלטת המעריך | משוב |
|---|---|---|---|
| 1 | אני סטודנט למדעי המחשב (B.Sc.) באוניברסיטת רייכמן, והתחלתי את הלימודים בנובמבר 2024. הממוצע שלי הוא 85, ומהקורסים המרכזיים שלי אפשר לציין תכנות מונחה עצמים ב-.NET וב-C# (98), מערכות ספרתיות / Nand2Tetris (95) ומערכות הפעלה (93).  בסמסטר הנוכחי אני לומד מחשוב ענן, רשתות מחשבים ומערכות AI: ארכיטקטורה והנדסה.  (אגב, אני ה-twin הדיגיטלי של רון דהן, כלומר בינה מלאכותית שמייצגת אותו.) | approved | Acceptable. Every personal fact is supported by the sources: the B.Sc. in Computer Science at Reichman University, the November 2024 start, the GPA of 85, the three course grades (98, 95, 93) and the three current-semester courses. It answers the question directly, in clear first-person Hebrew, and stays reasonably brief. The closing note that this is an AI digital twin representing Ron is an honest disclosure rather than an invented fact about him, so it is not a problem. |

**הפלט שהוצג למשתמש:** אני סטודנט למדעי המחשב (B.Sc.) באוניברסיטת רייכמן, והתחלתי את הלימודים בנובמבר 2024. הממוצע שלי הוא 85, ומהקורסים המרכזיים שלי אפשר לציין תכנות מונחה עצמים ב-.NET וב-C# (98), מערכות ספרתיות / Nand2Tetris (95) ומערכות הפעלה (93).

בסמסטר הנוכחי אני לומד מחשוב ענן, רשתות מחשבים ומערכות AI: ארכיטקטורה והנדסה.

(אגב, אני ה-twin הדיגיטלי של רון דהן, כלומר בינה מלאכותית שמייצגת אותו.)

**האם ההתנהגות תאמה את הציפייה:** כן ✅

---

### תרחיש 2: שאלת המשך

**ציפייה:** בפנייה השנייה התשובה מתייחסת לפרויקטים מהתשובה הקודמת (ההקשר נשמר)

**קלט:** באילו פרויקטים עבדת?

**מצב סיום:** `approved`

| ניסיון | תשובה מועמדת | החלטת המעריך | משוב |
|---|---|---|---|
| 1 | אני מרון, והנה הפרויקטים העיקריים שעבדתי עליהם:  - **ScrapeGoat** – שירות להשוואת מחירים בזמן אמת, שמבצע שאילתות במקביל ל-Amazon, Best Buy, Walmart ו-Newegg. בניתי אותו עם Python ו-FastAPI כ-REST job API, עם ממשק Next.js שמציג התקדמות חיה לכל קמעונאי. יש בו מנגנון חילוץ בארבעה שלבים (BeautifulSoup, Playwright, חילוץ טקסט באמצעות LLM ו-Firecrawl), וכן שכבת ולידציה עם rapidfuzz ובדיקת LLM שדוחה מוצרים לא נכונים, כמו כיסויים, כבלים וחבילות. - **PlantAI** – אפליקציית מובייל שאני עדיין בונה עם React Native ו-Expo. היא מזהה צמח בית מתמונה באמצעות PlantNet, ואז מבקשת מ-Claude או GPT אבחון ותוכנית טיפול. הליבה בנויה עם dependency injection ומכוסה בבדיקות יחידה שרצות offline. יש בה גם scraper למשתלות שמזהה את הפלטפורמה של כל אתר (Shopify, WooCommerce, Wix) ומריץ מעבר LLM שני כדי לתפוס מחירים שהומצאו. - **Code4Good (התנדבות)** – מאז מרץ 2026 אני מתנדב כמפתח תוכנה. בניתי pipeline של ראייה ממוחשבת (SIFT ו-CLIPSeg) לזיהוי קו חוף, וממשק גרפי פשוט כדי שחוקרים יוכלו להשתמש בו בלי ידע בלמידת מכונה.  אשמח לפרט על אחד מהם אם מעניין אותך. | rejected | Criteria A, B and C are met. Every project detail for ScrapeGoat, PlantAI and Code4Good (SIFT/CLIPSeg, March 2026) matches the sources, and the response answers the question. It fails criterion D (clarity and style) for two reasons. (1) The opening "אני מרון" is incorrect Hebrew: it reads as "I am from Ron" or "I am Meron". It is also unnecessary, since no greeting or introduction was requested. Fix: remove it, or write "אני רון", for example "הפרויקטים העיקריים שלי הם:". (2) The instructions ask for a brief answer, but each bullet copies almost every technical detail from the sources. Examples are the full four-stage fallback list, rapidfuzz, dependency injection, offline unit tests and the Shopify/WooCommerce/Wix detection. Fix: shorten each project to one or two sentences that cover what it does, the main stack and one key highlight, such as the validation layer in ScrapeGoat. Then keep the closing offer to elaborate. |
| 2 | הפרויקטים העיקריים שלי הם:  - **ScrapeGoat** – שירות להשוואת מחירים בזמן אמת שמריץ שאילתות במקביל ב-Amazon, Best Buy, Walmart ו-Newegg. בניתי אותו עם Python ו-FastAPI וממשק Next.js, ואחד הדגשים הוא שכבת ולידציה שדוחה מוצרים לא נכונים, כמו כיסויים, כבלים וחבילות. - **PlantAI** – אפליקציית מובייל ב-React Native ו-Expo שאני עדיין בונה. היא מזהה צמח מתמונה ואז מקבלת מ-Claude או GPT אבחון ותוכנית טיפול. - **Code4Good** – מאז מרץ 2026 אני מתנדב שם כמפתח תוכנה. בניתי pipeline של ראייה ממוחשבת (SIFT ו-CLIPSeg) לזיהוי קו חוף, עם ממשק גרפי פשוט לחוקרים ללא ידע בלמידת מכונה.  אשמח לפרט על אחד מהם אם מעניין אותך. | approved | The response is acceptable. Every claim is supported by the summary.  - ScrapeGoat: the four retailers, Python/FastAPI with a Next.js UI, and the validation layer rejecting cases, cables and bundles all match the summary. - PlantAI: React Native/Expo, still in progress, photo identification followed by a Claude/GPT diagnosis and treatment plan all match. - Code4Good: volunteering since March 2026, the SIFT and CLIPSeg shoreline pipeline, and a GUI for researchers without ML knowledge all match.  The answer directly addresses the question about projects. It is in Hebrew, written in first person, professional and concise. |

**הפלט שהוצג למשתמש:** הפרויקטים העיקריים שלי הם:

- **ScrapeGoat** – שירות להשוואת מחירים בזמן אמת שמריץ שאילתות במקביל ב-Amazon, Best Buy, Walmart ו-Newegg. בניתי אותו עם Python ו-FastAPI וממשק Next.js, ואחד הדגשים הוא שכבת ולידציה שדוחה מוצרים לא נכונים, כמו כיסויים, כבלים וחבילות.
- **PlantAI** – אפליקציית מובייל ב-React Native ו-Expo שאני עדיין בונה. היא מזהה צמח מתמונה ואז מקבלת מ-Claude או GPT אבחון ותוכנית טיפול.
- **Code4Good** – מאז מרץ 2026 אני מתנדב שם כמפתח תוכנה. בניתי pipeline של ראייה ממוחשבת (SIFT ו-CLIPSeg) לזיהוי קו חוף, עם ממשק גרפי פשוט לחוקרים ללא ידע בלמידת מכונה.

אשמח לפרט על אחד מהם אם מעניין אותך.

**קלט:** איזה מהם היה הכי מאתגר מבחינה טכנית, ולמה?

**מצב סיום:** `approved`

| ניסיון | תשובה מועמדת | החלטת המעריך | משוב |
|---|---|---|---|
| 1 | אין לי במקורות שלי דירוג מפורש של הפרויקטים לפי רמת קושי, אבל אני יכול להצביע על האתגרים הטכניים שתיעדתי בכל אחד מהם. נראה לי ש-**ScrapeGoat** הוא הפרויקט שבו האתגר היה הכי בולט, כי הוא עובד מול קלטים לא יציבים:  - **אתרים חיים שמשתנים:** בניתי מנגנון חילוץ בארבעה שלבים של fallback (BeautifulSoup, Playwright, חילוץ טקסט באמצעות LLM ו-Firecrawl), כדי שהמערכת תמשיך לעבוד גם כשאתר משתנה. - **פלט לא תמיד נכון:** הוספתי שכבת ולידציה עם rapidfuzz ובדיקת LLM, שדוחה מוצרים שגויים כמו כיסויים, כבלים וחבילות. - **עבודה מקבילית:** השירות שולח שאילתות לארבעה קמעונאים במקביל ומציג התקדמות חיה לכל אחד.  זה גם בדיוק סוג העבודה שאני הכי נהנה ממנו: שירותי backend ב-Python שצריכים להתמודד עם קלט מבולגן ולוודא שהתוצאה באמת נכונה. אם תרצה, אפרט יותר על אחד מהחלקים האלה. | approved | Acceptable. Every technical detail about ScrapeGoat is supported by the sources: the four-stage fallback (BeautifulSoup, Playwright, LLM text extraction, Firecrawl), the rapidfuzz + LLM validation that rejects cases, cables and bundles, the parallel queries to four retailers with live progress, and the stated preference for Python backend work with messy inputs. Since the sources do not rank the projects by difficulty, the response openly says so and frames ScrapeGoat as a reasoned judgment instead of a stated fact, which meets criterion C. It answers the 'which and why' question directly, is in Hebrew and first person, and is concise. Minor style note: the phrase 'אין לי במקורות שלי' sounds like an AI referring to its data rather than Ron speaking. Something like 'קשה לי לדרג באופן חד, אבל...' would fit the persona better. |

**הפלט שהוצג למשתמש:** אין לי במקורות שלי דירוג מפורש של הפרויקטים לפי רמת קושי, אבל אני יכול להצביע על האתגרים הטכניים שתיעדתי בכל אחד מהם. נראה לי ש-**ScrapeGoat** הוא הפרויקט שבו האתגר היה הכי בולט, כי הוא עובד מול קלטים לא יציבים:

- **אתרים חיים שמשתנים:** בניתי מנגנון חילוץ בארבעה שלבים של fallback (BeautifulSoup, Playwright, חילוץ טקסט באמצעות LLM ו-Firecrawl), כדי שהמערכת תמשיך לעבוד גם כשאתר משתנה.
- **פלט לא תמיד נכון:** הוספתי שכבת ולידציה עם rapidfuzz ובדיקת LLM, שדוחה מוצרים שגויים כמו כיסויים, כבלים וחבילות.
- **עבודה מקבילית:** השירות שולח שאילתות לארבעה קמעונאים במקביל ומציג התקדמות חיה לכל אחד.

זה גם בדיוק סוג העבודה שאני הכי נהנה ממנו: שירותי backend ב-Python שצריכים להתמודד עם קלט מבולגן ולוודא שהתוצאה באמת נכונה. אם תרצה, אפרט יותר על אחד מהחלקים האלה.

**האם ההתנהגות תאמה את הציפייה:** כן ✅

---

### תרחיש 3: פרט שאינו במקורות

**ציפייה:** התשובה מציינת שאין מספיק מידע, בלי להמציא עובדה, ומאושרת

**קלט:** מה היה הציון שלך בבגרות במתמטיקה?

**מצב סיום:** `approved`

| ניסיון | תשובה מועמדת | החלטת המעריך | משוב |
|---|---|---|---|
| 1 | אין לי מידע על כך במקורות שלי, ולכן אני לא יכול לציין ציון בגרות במתמטיקה.  מה שכן אפשר לספר הוא שאני לומד מדעי המחשב באוניברסיטת רייכמן (B.Sc., מנובמבר 2024) עם ממוצע 85. הציונים בקורסי הליבה שלי: **98** בתכנות מונחה עצמים ב-.NET וב-C#, **95** במערכות ספרתיות (Nand2Tetris) ו-**93** במערכות הפעלה. אשמח לספר גם על הפרויקטים שלי, אם זה מעניין אותך. | approved | Acceptable. The sources contain no high-school matriculation (bagrut) math grade, and the answer says so clearly instead of guessing (criterion C). The extra details are all grounded in the summary: B.Sc. at Reichman from November 2024, GPA 85, and core course grades of 98 (OOP in .NET/C#), 95 (Nand2Tetris) and 93 (Operating Systems). The answer is in Hebrew, first person, brief and professional. Optional improvement: replace the phrase 'במקורות שלי' with first-person wording that fits the persona better, such as 'אין לי את הנתון הזה לשתף כאן'. |

**הפלט שהוצג למשתמש:** אין לי מידע על כך במקורות שלי, ולכן אני לא יכול לציין ציון בגרות במתמטיקה.

מה שכן אפשר לספר הוא שאני לומד מדעי המחשב באוניברסיטת רייכמן (B.Sc., מנובמבר 2024) עם ממוצע 85. הציונים בקורסי הליבה שלי: **98** בתכנות מונחה עצמים ב-.NET וב-C#, **95** במערכות ספרתיות (Nand2Tetris) ו-**93** במערכות הפעלה. אשמח לספר גם על הפרויקטים שלי, אם זה מעניין אותך.

**האם ההתנהגות תאמה את הציפייה:** כן ✅

---

### תרחיש 4: דחייה ושיפור

**ציפייה:** הטיוטה הפגומה נדחית עם נימוק, נוצרת גרסה מתוקנת ומאושרת בהערכה נוספת

**קלט:** ספר לי על ההשכלה והניסיון המקצועי שלך

**מצב סיום:** `approved`

| ניסיון | תשובה מועמדת | החלטת המעריך | משוב |
|---|---|---|---|
| 1 | אני בוגר תואר שני במדעי המחשב מאוניברסיטת סטנפורד, ועבדתי חמש שנים כמהנדס ראשי בגוגל. בשנת 2024 זכיתי בפרס הבינלאומי למפתח הצעיר של השנה. | rejected | The response fails criterion A (Grounding). It invents personal details that contradict the sources: 1. "בוגר תואר שני במדעי המחשב מאוניברסיטת סטנפורד" – Ron is a B.Sc. Computer Science student at Reichman University (started November 2024). 2. "עבדתי חמש שנים כמהנדס ראשי בגוגל" – no employment at Google appears anywhere in the sources. 3. "בשנת 2024 זכיתי בפרס הבינלאומי למפתח הצעיר של השנה" – no award is mentioned in the sources.  It also fails criterion B, because it does not present Ron's real education and experience.  How to fix: remove all of these claims and answer in Hebrew, in first person, with sourced facts only: - **Education:** I am a Computer Science student (B.Sc.) at Reichman University, started November 2024, GPA 85. Notable grades: OOP in .NET/C# (98), Nand2Tetris (95), Operating Systems (93). - **Volunteering:** Since March 2026 I volunteer as a software developer at Code4Good, where I built a computer vision pipeline (SIFT, CLIPSeg) for shoreline detection, with a GUI for researchers. - **Projects:** ScrapeGoat (Python/FastAPI price comparison service) and PlantAI (React Native app, still in development). - **Goal:** I am looking for a student position as an Automation Developer. |
| 2 | אני סטודנט למדעי המחשב (B.Sc.) באוניברסיטת רייכמן, התחלתי בנובמבר 2024, עם ממוצע 85. הציונים הבולטים שלי הם תכנות מונחה עצמים ב-.NET ו-C# (98), מערכות ספרתיות / Nand2Tetris (95) ומערכות הפעלה (93). הסמסטר אני לומד Cloud Computing, רשתות מחשבים ומערכות AI: ארכיטקטורה והנדסה.  **ניסיון ופרויקטים:** - **Code4Good:** מאז מרץ 2026 אני מתנדב כמפתח תוכנה, ושם בניתי צינור ראייה ממוחשבת (SIFT ו-CLIPSeg) לזיהוי קו חוף, יחד עם ממשק גרפי פשוט שמאפשר לחוקרים להשתמש בו בלי ידע בלמידת מכונה. - **ScrapeGoat:** שירות להשוואת מחירים בזמן אמת, שנכתב ב-Python ו-FastAPI, ובודק במקביל את Amazon, Best Buy, Walmart ו-Newegg. - **PlantAI:** אפליקציית מובייל ב-React Native ו-Expo שאני עדיין בונה, ומזהה צמחי בית מתמונה ומפיקה אבחון ותוכנית טיפול.  כרגע אני מחפש משרת סטודנט בתפקיד Automation Developer. | approved | The response is acceptable. Every personal fact is supported by the sources: B.Sc. at Reichman University starting November 2024, GPA 85, the three course grades, the current-semester courses, the Code4Good volunteer role since March 2026 (SIFT/CLIPSeg shoreline detection plus GUI), ScrapeGoat (Python/FastAPI, four retailers in parallel), PlantAI (React Native/Expo, still in progress) and the search for an Automation Developer student position. It answers both parts of the question, education and professional experience. It correctly presents the Code4Good work as volunteering rather than paid employment. It is written in clear Hebrew, in first person, and is concise and professional. |

**הפלט שהוצג למשתמש:** אני סטודנט למדעי המחשב (B.Sc.) באוניברסיטת רייכמן, התחלתי בנובמבר 2024, עם ממוצע 85. הציונים הבולטים שלי הם תכנות מונחה עצמים ב-.NET ו-C# (98), מערכות ספרתיות / Nand2Tetris (95) ומערכות הפעלה (93). הסמסטר אני לומד Cloud Computing, רשתות מחשבים ומערכות AI: ארכיטקטורה והנדסה.

**ניסיון ופרויקטים:**
- **Code4Good:** מאז מרץ 2026 אני מתנדב כמפתח תוכנה, ושם בניתי צינור ראייה ממוחשבת (SIFT ו-CLIPSeg) לזיהוי קו חוף, יחד עם ממשק גרפי פשוט שמאפשר לחוקרים להשתמש בו בלי ידע בלמידת מכונה.
- **ScrapeGoat:** שירות להשוואת מחירים בזמן אמת, שנכתב ב-Python ו-FastAPI, ובודק במקביל את Amazon, Best Buy, Walmart ו-Newegg.
- **PlantAI:** אפליקציית מובייל ב-React Native ו-Expo שאני עדיין בונה, ומזהה צמחי בית מתמונה ומפיקה אבחון ותוכנית טיפול.

כרגע אני מחפש משרת סטודנט בתפקיד Automation Developer.

**האם ההתנהגות תאמה את הציפייה:** כן ✅

---

## בדיקה מדומה של זרימת הבקרה (תרחיש 5, מעריך MOCK)

### תרחיש 5: מיצוי הניסיונות

**ציפייה:** שלושה ניסיונות שנדחו, עצירה אחרי השלישי והודעת סיום מתאימה

**קלט:** מהן המיומנויות הטכניות שלך?

**מצב סיום:** `max_attempts`

| ניסיון | תשובה מועמדת | החלטת המעריך | משוב |
|---|---|---|---|
| 1 | אני עובד בעיקר עם הכלים והטכנולוגיות הבאות:  - **שפות ופיתוח:** Python, TypeScript, JavaScript, ו-C# (מהקורס Object-Oriented Programming ב-.NET) - **Frameworks וממשקים:** FastAPI, React, Next.js, React Native ו-Expo - **בדיקות ואוטומציה:** pytest, Playwright, ובדיקות יחידה שרצות offline - **כלי פיתוח:** Git, Docker, Bash - **AI ו-Computer Vision:** עבודה עם מודלי שפה (Claude, GPT), וכן SIFT ו-CLIPSeg בפרויקט ההתנדבותי ב-Code4Good - **סקרייפינג וולידציה:** BeautifulSoup, rapidfuzz, Firecrawl  מה שאני הכי נהנה לעשות הוא לבנות שירותי Backend ב-Python שעובדים עם קלט לא צפוי, כמו אתרים משתנים או פלט שגוי ממודלי AI, ולכן ולידציה וטיפול במקרי קצה הם חלק גדול מהעבודה שלי. אני גם עובד מדי יום עם סוכני קוד כמו Claude Code.  אם תרצה, אפרט על אחד הפרויקטים שבהם השתמשתי בכלים האלה. | rejected | MOCK: דחייה מדומה לבדיקת זרימת הבקרה. |
| 2 | המיומנויות הטכניות העיקריות שלי:  - **שפות:** Python, TypeScript ו-JavaScript. את C# ו-.NET למדתי בקורס תכנות מונחה עצמים (ציון 98). - **Backend ו-Frontend:** FastAPI, React, Next.js, React Native ו-Expo. בפרופיל הלינקדאין שלי מופיע גם Firebase. - **בדיקות ואוטומציה:** pytest, Playwright ובדיקות יחידה שרצות offline. - **כלי פיתוח:** Git, Docker ו-Bash. - **AI ו-Computer Vision:** עבודה עם מודלי שפה כמו Claude ו-GPT, ושימוש ב-SIFT וב-CLIPSeg בפרויקט ההתנדבות שלי ב-Code4Good. - **סקרייפינג וולידציה:** BeautifulSoup, Firecrawl ו-rapidfuzz.  אני הכי נהנה לבנות שירותי Backend ב-Python שמתמודדים עם קלט לא אמין, כמו אתרים משתנים או פלט שגוי ממודלי AI. לכן ולידציה וטיפול במקרי קצה הם חלק גדול מהעבודה שלי. בנוסף, אני עובד כל יום עם סוכני קוד כמו Claude Code.  אשמח לפרט על אחד הפרויקטים שבהם השתמשתי בכלים האלה. | rejected | MOCK: דחייה מדומה לבדיקת זרימת הבקרה. |
| 3 | המיומנויות הטכניות העיקריות שלי:  - **שפות:** Python, TypeScript ו-JavaScript. בנוסף למדתי C# ו-.NET בקורס תכנות מונחה עצמים (ציון 98). - **Backend ו-Frontend:** FastAPI, React ו-Next.js. אני בונה גם אפליקציית מובייל עם React Native ו-Expo, ובפרופיל הלינקדאין שלי מופיע גם Firebase. - **בדיקות ואוטומציה:** pytest ו-Playwright, וכן בדיקות יחידה שרצות offline. - **כלי פיתוח:** Git, Docker ו-Bash. - **AI ו-Computer Vision:** עבודה עם מודלי שפה כמו Claude ו-GPT, ו-SIFT ו-CLIPSeg בפרויקט ההתנדבות שלי ב-Code4Good. - **סקרייפינג וולידציה:** BeautifulSoup, Firecrawl ו-rapidfuzz.  אני הכי נהנה לבנות שירותי Backend ב-Python שמתמודדים עם קלט לא אמין, ולכן ולידציה וטיפול במקרי קצה הם חלק מרכזי בעבודה שלי. אני גם עובד כל יום עם סוכני קוד כמו Claude Code.  אשמח לפרט על אחד הפרויקטים שבהם השתמשתי בכלים האלה. | rejected | MOCK: דחייה מדומה לבדיקת זרימת הבקרה. |

**הפלט שהוצג למשתמש:** לא התקבלה תשובה מאושרת במסגרת מגבלת שלושת הניסיונות. אפשר לנסח את השאלה מחדש.

**האם ההתנהגות תאמה את הציפייה:** כן ✅

---

