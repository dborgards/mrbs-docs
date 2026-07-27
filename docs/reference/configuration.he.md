# הפניה לתצורה

דף זה ממפה משימות נפוצות לקבוצת ההגדרות הרלוונטית ב-MRBS 1.12.2. ברירות המחדל המוסמכות וההערות המפורטות נשארות ב-`web/systemdefaults.inc.php` וב-`web/areadefaults.inc.php` מהגרסה 1.12.2.

## הגדרות ליבה

| משימה | הגדרה |
| --- | --- |
| הגדר את אזור הזמן להתקנה | `$timezone` |
| בחר MySQL או PostgreSQL | `$dbsys` |
| הגדר גישה למסד הנתונים | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| שנה קידומת טבלה | `$db_tbl_prefix` |
| הגדר את התנהגות כתובת האתר הבסיסית | `$url_base` והגדרות כתובת URL קשורות |
| אפשר ריבוי אתרים | `$multisite` |

## לוח שנה ותצוגה

| משימה | הגדרה |
| --- | --- |
| תצוגת ברירת מחדל | `$default_view` |
| תחילת שבוע | `$weekstarts` |
| עבודה בימי חול | `$weekdays` |
| מיני לוחות שנה | `$display_mincals` |
| ציר זמן | `$show_timeline` |
| פורמטים של תאריך ושעה | `$datetime_formats` |
| מצב קיוסק | `$kiosk_mode_enabled` |

## אימות וגישה

| משימה | הגדרה |
| --- | --- |
| בחר אימות | `$auth["type"]` |
| בחר שיטת ניהול הפעלה | `$auth["session"]` |
| חסום גישה למשתמשים שאינם מחוברים | `$auth['deny_public_access']` |
| הגבל את ההזמנה למנהלים | `$auth['only_admin_can_book']` |
| דרוש ממנהלי מערכת לציית למדיניות | `$auth['admin_must_obey_policies']` |
| הגדר את LDAP | `$ldap_*` הגדרות |
| הגדר את SAML | `$auth['saml']` הגדרות |

## דוא"ל

| משימה | הגדרה |
| --- | --- |
| בחר מנגנון שליחה | `$mail_settings['admin_backend']` |
| שולח | `$mail_settings['from']` |
| נמעני ברירת מחדל | `$mail_settings['recipients']` |
| אירועי הזמנה הגורמים לשליחת הודעה | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| חיבור SMTP | `$smtp_settings` |
| צרף את iCalendar | `$mail_settings['icalendar']` |

## דוחות וייצוא

| משימה | הגדרה |
| --- | --- |
| טווח ברירת מחדל לדוח | `$default_report_days` |
| מפרידי CSV וקידוד | `$csv_*` הגדרות |
| מפתחות דיווח ציבוריים | `$report_keys_enabled`, `$report_keys` |
| רשימת היתרים של אזור ציבורי/חדר | `$report_open_areas`, `$report_open_rooms` |

## ברירת מחדל של אזור

`web/areadefaults.inc.php` מכיל ברירות מחדל של אזור חדש עבור:

- מצב זמן או תקופה;
- רזולוציה ושעות פתיחה;
- מגבלות מקדמה ומשך;
- מגבלות שימוש;
- פרטיות;
- אישור, תזכורות ואישור;
- רישום; ו
- סוגי הזמנות.

הגדר אזורים קיימים דרך ממשק האינטרנט.
