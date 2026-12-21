# התקנה

התקנה של MRBS כוללת שלושה חלקים: קבצי יישומים, טבלאות מסד נתונים ותצורת אתר.

## 1. התקן את קבצי היישום

הורד את מהדורת MRBS 1.14.0 וחלץ אותה מחוץ לתיקייה הציבורית של שרת האינטרנט. פרסם את תוכן הספרייה `web/` בכתובת שבה MRBS אמור להיות זמין.

לדוגמה:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

הגדר את שרת האינטרנט כך ש-`/var/www/mrbs` הוא שורש מסמך היישום או שנחשף כנתיב ייעודי.

!!! warning "פרסם רק את ספריית היישומים"

    המהדורה מכילה סקריפטים של מסד נתונים וקבצי פרויקטים מחוץ ל-`web/`. הם לא צריכים להיות נגישים לציבור.

## 2. צור את מסד הנתונים

=== "MySQL או MariaDB"

    צור את מסד הנתונים ולאחר מכן טען את הסכימה שסופקה עם המהדורה:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    צור מסד נתונים UTF-8 וטען את הסכימה PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    עיין ב-`grant.pg.sql` אם חשבון מסד הנתונים שבו משתמש היישום זקוק להרשאות מפורשות.

הסקריפטים של הסכימה משתמשים בקידומת הטבלה `mrbs_`. אם תשנה את `$db_tbl_prefix`, החל את אותה קידומת באופן עקבי על הסכימה.

## 3. צור את התצורה

העתק את הקובץ לדוגמה:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

ערוך את `config.inc.php` והגדר לפחות את אזור הזמן וחיבור מסד הנתונים:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

שמרו את `$db_login` ואת `$db_password` בקובץ מחוץ לתיקיית השורש של האתר. טענו אותו מתוך `config.inc.php` באמצעות נתיב מוחלט.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

עבור PostgreSQL, השתמש ב:

```php
$dbsys = "pgsql";
```

אפשרו רק לחשבון שרת האינטרנט ולמנהלי מערכת מהימנים לקרוא את שני הקבצים.

בשיטת `db` יש להגדיר ב־`$url_base` כתובת ציבורית מלאה עם פרוטוקול, שם שרת ונתיב לאיפוס הסיסמה. אחרת הקישור מוסתר ובקשות איפוס חוזרות לדף הכניסה.

## 4. פתח את MRBS

בקר בכתובת האתר שהוגדרה, לדוגמה:

```text
https://rooms.example.org/
```

עם ברירת המחדל של שיטת האימות `db`, MRBS מבקש ממך ליצור את המנהל הראשון. המשך עם [הגדרה ראשונה](first-setup.md).

## בעלות על תצורה

אין לערוך את `systemdefaults.inc.php` או `areadefaults.inc.php`. העתק רק את ההגדרות שאתה צריך כדי לעקוף אל `config.inc.php`.

ההפרדה הזו חשובה במהלך השדרוגים:

- `systemdefaults.inc.php` מכיל ברירות מחדל של יישומים;
- `areadefaults.inc.php` מכיל ברירות מחדל עבור אזורים חדשים שנוצרו;
- `config.inc.php` מכיל את העקיפות הספציפיות להתקנה שלך.
