# הפניה לתצורה

דף זה ממפה משימות נפוצות לקבוצת ההגדרות הרלוונטית ב-MRBS 1.14.2. ברירות המחדל המוסמכות וההערות המפורטות נשארות ב-`web/systemdefaults.inc.php` וב-`web/areadefaults.inc.php` מהגרסה 1.14.2.

## הגדרות ליבה

| משימה | הגדרה |
| --- | --- |
| הגדר את אזור הזמן להתקנה | `$timezone` |
| בחר MySQL או PostgreSQL | `$dbsys` |
| הגדר גישה למסד הנתונים | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| שנה קידומת טבלה | `$db_tbl_prefix` |
| הגדר את התנהגות כתובת האתר הבסיסית | `$url_base` והגדרות כתובת URL קשורות |
| אפשר ריבוי אתרים | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[איפוס סיסמה](../authentication/database.md)

בשיטת `db` יש להגדיר ב־`$url_base` כתובת ציבורית מלאה עם פרוטוקול, שם שרת ונתיב לאיפוס הסיסמה. אחרת הקישור מוסתר ובקשות איפוס חוזרות לדף הכניסה.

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
| ICU / `strftime` | `$force_strftime = false` |

הסירו את `$clipped`. התצוגה החודשית עדיין משתמשת ב־`$clipped_month`.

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
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · איפוס סיסמה | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

הבקשה הראשונה אחרי 24 שעות מרעננת את הפרופיל. ערך 0 מבטל את הרענון. בשימוש במנגנון הפנימי של PHP אין הצפנה של נתוני ההפעלה בידי MRBS.

## דוא"ל

| משימה | הגדרה |
| --- | --- |
| בחר מנגנון שליחה | `$mail_settings['admin_backend']` |
| שולח | `$mail_settings['from']` |
| נמעני ברירת מחדל | `$mail_settings['recipients']` |
| אירועי הזמנה הגורמים לשליחת הודעה | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| חיבור SMTP | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| צרף את iCalendar | `$mail_settings['icalendar']` |

## דוחות וייצוא

| משימה | הגדרה |
| --- | --- |
| טווח ברירת מחדל לדוח | `$default_report_days` |
| מפרידי CSV וקידוד | `$csv_*` הגדרות |
| מפתחות דיווח ציבוריים | `$report_keys_enabled`, `$report_keys` |
| רשימת היתרים של אזור ציבורי/חדר | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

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

[מדיניות הזמנה](../admin-guide/booking-policies.md) · `$exempt_types`
