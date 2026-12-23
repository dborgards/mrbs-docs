# התראות באימייל

MRBS יכול להודיע למנהלי מערכת, אנשי קשר בחדר, יוצרי הזמנות ונמענים אחרים כאשר ההזמנות משתנות.

## בחירת מנגנון השליחה

MRBS 1.14.2 תומך בפונקציית הדואר של PHP, ב-Sendmail, ב-qmail וב-SMTP. בדרך כלל SMTP הוא המנגנון הקל ביותר לאבחון ולאבטחה.

```php
$mail_settings['admin_backend'] = 'smtp';

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

כברירת מחדל, SMTP עם אימות מחייב TLS. אם `$smtp_settings['secure']` ריק, נעשה שימוש ב־STARTTLS.

אל תפרסם אישורי דואר.

## הגדר את השולח והנמענים

הגדר כתובת שולח חוקית והחליט אילו תפקידים מקבלים הודעות:

```php
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['recipients'] = 'facilities@example.org';

$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

אתה יכול להפעיל באופן עצמאי הודעות עבור הזמנות חדשות, שנמחקו ונמחקו.

לפני שליחת פרטים בדוא״ל, MRBS בודק את ההרשאה לערוך את ההזמנה המקורית. אם השינוי מבוטל, המערכת מוחקת את ההתראות הממתינות.

## תוכן ההודעה

הודעות יכולות לכלול:

- פרטי הזמנה;
- עיצוב HTML; ו
- קובץ מצורף של iCalendar.

שקול פרטיות לפני שתכלול פרטים מלאים. דוא"ל עוזב את גבול בקרת הגישה של האפליקציה.

## אבטחת התעבורה

השאר אימות עמית ושם מארח פעיל עבור SMTP TLS:

```php
$smtp_settings['ssl_verify_peer'] = true;
$smtp_settings['ssl_verify_peer_name'] = true;
$smtp_settings['ssl_allow_self_signed'] = false;
```

התקן את רשות האישורים הנכונה במקום להשבית את האימות.

## הודעות בדיקה

צור, שנה ומחק הזמנת בדיקה. בדוק:

- כתובות שולח וכתובות תשובה;
- מיועדים למקבלי 'אל' ו'עותק';
- מסירת מנהל אזור וחדר;
- עיבוד HTML וטקסט רגיל;
- התנהגות מצורף של iCalendar; ו
- דואר-שרת יומן כאשר הודעה לא מגיעה.

הפעל את `$mail_settings['debug']` באופן זמני בלבד והבטח שפלט ניפוי באגים לא יכול לחשוף אישורים למשתמשים.

[איפוס סיסמה](../authentication/database.md) · `$url_base`
