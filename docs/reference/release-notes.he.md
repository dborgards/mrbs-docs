# הערות המהדורה של MRBS 1.14.2

[שדרוג](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [הפעלות באמצעות עוגיות](../operations/upgrading.md#cookie-upgrade) · MRBS מתעלם ממפתח החתימה הישן שהיה ידוע לכול וברירת המחדל היא לקשור הפעלות באמצעות עוגיות לכתובת ה־IP של הלקוח.
- לכל הפעלה באמצעות עוגייה יש מועד תפוגה משלה. שמירת ההפעלה כבר אינה מוסיפה שורות לטבלה `variables`.
- [Multisite](../operations/multisite.md) · ציינו ב־`site` שם של תיקייה אחת. עבור `.`, `..` או שמות המכילים `/`, `\` או בית אפס, MRBS מחזיר HTTP 403.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · כברירת מחדל, MRBS מסתיר ביומן השגיאות שמות משתמש, סיסמאות ומפתחות לאיפוס סיסמה ולגישה לדוחות בנתוני GET ו־POST.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [ייבוא לוח שנה באמצעות כתובת URL](../operations/upgrading.md#calendar-url) · השתמשו בכתובת HTTP או HTTPS הסופית. שם המארח חייב להפנות לכתובות IP ציבוריות בלבד ושרת האינטרנט צריך להיות מסוגל להתחבר אליו ישירות. MRBS אינו עוקב אחר הפניות.
- MRBS חוסם הפניות לאתרים אחרים דרך קישורי התחברות ששונו בזדון.
- מנהלי משתמשים אינם יכולים לערוך חשבונות שרמת הגישה שלהם גבוהה משלהם.
- לפני שליחת פרטים בדוא״ל, MRBS בודק את ההרשאה לערוך את ההזמנה המקורית. אם השינוי מבוטל, המערכת מוחקת את ההתראות הממתינות.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · הודעות ייבוא על אזורים וחדרים חדשים ועל מספר האירועים משתמשות כעת ב־MessageFormatter. גם ללא `intl` יש תמיכה בתחביר הגרש של ICU.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- הגרסה מתקנת פרצות XSS בהודעות ייבוא לוח שנה ובתצוגת ההדפסה של DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- שיטת [`config`](../authentication/index.md) אינה כוללת עוד חשבונות לדוגמה. הגדירו משתמשים משלכם במערך `$auth['user']` בקובץ `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- כברירת מחדל, אימות [LDAP](../authentication/ldap.md) באמצעות סיסמה מחייב LDAPS או StartTLS. אם StartTLS נכשל, החיבור תמיד נדחה.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- כברירת מחדל, [POP3](../authentication/external.md#pop3) עם USER/PASS מחייב חיבור מוצפן.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- כברירת מחדל, [SMTP](../admin-guide/email.md) עם אימות מחייב TLS. אם `$smtp_settings['secure']` ריק, נעשה שימוש ב־STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- הסירו את כל העותקים הישנים של `checklang.php` מתיקיית האתר. הפעילו את [`check_language.php`](../admin-guide/text-and-translations.md) בעותק לבדיקה. הגישה מותרת רק למנהלי מערכת שמופיעים ברשימה `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- הודעות על מגבלות הזמנה, מספר נרשמים ואיפוס סיסמה משתמשות כעת ב־MessageFormatter. תבניות `sprintf` ישנות בתוך `$vocab_override` עדיין פועלות, אך העברת ערכים בעלי שם גורמת לאזהרה על תחביר מיושן.
- שמרו את `$db_login` ואת `$db_password` בקובץ מחוץ לתיקיית השורש של האתר. טענו אותו מתוך [`config.inc.php`](../admin-guide/config-file.md) באמצעות נתיב מוחלט.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- בייבוא לוח שנה MRBS מקודד את שמות הקבצים לפני הצגתם למניעת XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- עסקה במסד הנתונים מונעת מבקשות בו־זמניות להזמין את אותו חדר פעמיים לאותו זמן.
- שינוי סוג ההזמנה גורר בדיקה חוזרת של משך ההזמנה המרבי. יש להגדיר חריגים בנפרד לשעות ולתקופות.
- שינוי שם חדר שוב פועל עם PostgreSQL. שגיאות אזור מציגות תווים מיוחדים כראוי. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- בשיטות `ext` ו־`nw` יש להעביר ארגומנטים עם רווחים במערך. מחרוזות מפוצלות לפי רווחים גם בתוך מירכאות.
- הסירו את `$clipped`. התצוגה החודשית עדיין משתמשת ב־`$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [שמירה על מצייני המיקום](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- בשיטת `db` יש להגדיר ב־`$url_base` כתובת ציבורית מלאה עם פרוטוקול, שם שרת ונתיב לאיפוס הסיסמה. אחרת הקישור מוסתר ובקשות איפוס חוזרות לדף הכניסה. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- ייצוא CSV מוסיף גרש לפני טקסט שמתחיל באחד התווים `=`, `+`, `-`, `@`, `TAB`, `CR`. מספרים נשארים ללא שינוי. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- רק מנהלי הזמנות יכולים לבקש פרטים נוספים. משתמשים רגילים יכולים לשלוח תזכורות על ההזמנות שלהם בלבד. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
