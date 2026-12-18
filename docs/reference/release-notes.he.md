# הערות המהדורה של MRBS 1.13.3

[שדרוג](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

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
