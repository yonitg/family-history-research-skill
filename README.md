# מדריך מהיר: סקיל מחקר שורשים ובניית אתר משפחתי (עברית + English)

החבילה הזו מאפשרת לכל בן או בת משפחה להריץ מחקר שורשים ספקני, לתמלל עדויות וידאו ישירות מהשמע, לפנות לארכיונים בישראל ובחו״ל לפי הנהלים העדכניים, ולבנות ארכיון משפחתי דו-לשוני (עברית RTL + אנגלית LTR), אופליין ומאובטח בסיסמה — כולל עץ משפחה מתקדם (עץ דורות, מניפה 220° ורשימה), סיפור בפרקים, ציר זמן, מפת מסעות עולמית אמיתית, גלריית מסמכים, וידאו מסונכרן, בתי עלמין ומצבות, וכפתור שמירת עותק מקומי.

* **דף שיתוף והעתקת פרומפט בקליק:** [yonitg.github.io/family-history-research-skill](https://yonitg.github.io/family-history-research-skill/)
* **הורדת חבילת ZIP:** [family-history-research-skill.zip](https://yonitg.github.io/family-history-research-skill/family-history-research-skill.zip)

---

## מה חדש בגרסה המעודכנת?
- **כלל 5 הצירים למבוי סתום** (`Record-Gap Audit`, `independence_group`, בדיקת כפילות סריקות בסעיף 14 ביד ושם, ובדיקת שמות פרטיים זהים באשכנז).
- **נוהל CAPTCHA בשיתוף המשתמש** (השארת הלשונית פתוחה וקריאה למשתמש, ללא ויתור שקט על ארכיונים).
- **מאגרים מורחבים:** חברה קדישא חיפה (`kdh.org.il` + זיהוי באגי `GraveZ`), `JDC`, מאגר המעפילים (`maapilim.org.il`), `Routes to Roots`, `Duck Inspector` + סריקות פתוחות ב-`Babyn Yar Archive`, `Ukrainian Wikisource API`, `Polona`, `CBJ/JHI`, `evacuation.archive.uz`, וערוצים פרסיים/ספרדיים/מזרחיים (`AIU`, `CAHJP`, `Qatar Digital Library`).
- **כללי פנייה מאומתים:** `ISA` בטופס מקוון בלבד (`archives.gov.il`), יד ושם ב-`forms.yadvashem.org/contact-us`, וחוק סעיף 5 האוקראיני (שם + פטרונים + כתובת מגורים).

---

## מה יש בחבילה?
- `family-history-research/` — תיקיית הסקיל המלאה ל-Antigravity / Claude Code / כל סוכן תומך Skills (`SKILL.md`, `references/`, `scripts/encrypt_for_github_pages.py`).
- `START_PROMPT_ALL_IN_ONE.md` — פרומפט מוכן אחד הכולל את כל השיטה (מתאים לכל צ׳אט AI — Gemini / Claude / ChatGPT — בלי שום התקנה!).
- `README_HE_EN.md` — המדריך הזה.

## 3 דרכים פשוטות להשתמש בסקיל
1. **הכי קלה (ללא התקנה — Gemini / Claude / ChatGPT):** היכנסו ל[דף השיתוף](https://yonitg.github.io/family-history-research-skill/), לחצו **"העתק פרומפט"**, הדביקו בשיחה חדשה ומלאו את פרטי המשפחה שלכם.
2. **Antigravity (התקנה כסקיל קבוע):** העתיקו את `family-history-research` אל `~/.gemini/config/skills/family-history-research` (או `.agents/skills/` בפרויקט), וכתבו: `"השתמש בסקיל family-history-research כדי לחקור את המשפחה של [שם המשפחה] ולבנות אתר ארכיון דו-לשוני."`
3. **Claude Code / Cursor / סוכנים אחרים:** הניחו את `family-history-research/` בתוך `.agents/skills/` ועבדו בתיקייה ייעודית (`data/`, `assets/`, `transcripts/`, `research/`, `site/`).

## פרטיות אנשים חיים
עבור אנשים חיים שמרו והציגו **שם וקירבה בלבד** — ללא מספרי ת״ז, תאריכי לידה מלאים, כתובות או טלפונים. החבילה הזו אינה מכילה שום מידע אישי או משפחתי, ומיועדת לשיתוף חופשי.

---

# Quick Start Guide: Family History Research & Bilingual Archive Site

A self-contained, privacy-first genealogy research and bilingual archive-building skill (Hebrew RTL + English LTR). Works across Ashkenazi, Sephardi, Mizrahi, Iranian-Jewish, North African, Yemenite, Ottoman, and Eretz Yisrael lineages — from intake and audio testimony transcription to skeptical archival mining, offline inquiry drafting, and a password-protected 7-view interactive offline website encrypted with AES-256-GCM.

- **Shareable Landing Page (1-click Prompt Copy & ZIP):** [yonitg.github.io/family-history-research-skill](https://yonitg.github.io/family-history-research-skill/)
- **Direct ZIP Download:** [family-history-research-skill.zip](https://yonitg.github.io/family-history-research-skill/family-history-research-skill.zip)

## Contents
- `family-history-research/` — full agent skill (`SKILL.md`, `references/archives_and_emails.md`, `references/site_and_data_spec.md`, `scripts/encrypt_for_github_pages.py`).
- `START_PROMPT_ALL_IN_ONE.md` — single copy-paste prompt for **Gemini / Claude / ChatGPT** (zero setup).
- `README_HE_EN.md` — this guide.

## Privacy Reminder
Contains zero personal or family data. For living relatives in your own archive, keep **name and relation only** and always publish GitHub Pages sites encrypted with `scripts/encrypt_for_github_pages.py`.
