# การติดตั้ง

การติดตั้ง MRBS ประกอบด้วยสามส่วน ได้แก่ ไฟล์แอปพลิเคชัน ตารางฐานข้อมูล และการกำหนดค่าเฉพาะไซต์

## 1. ติดตั้งไฟล์แอปพลิเคชัน

ดาวน์โหลด MRBS 1.13.3 และแตกไฟล์ไว้นอกไดเรกทอรีเอกสารสาธารณะของเว็บเซิร์ฟเวอร์ จากนั้นเผยแพร่เนื้อหาในไดเรกทอรี `web/` ที่ URL ที่ต้องการให้ MRBS ใช้งานได้

ตัวอย่างเช่น:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.13.3.tar.gz -o mrbs-1.13.3.tar.gz
tar -xzf mrbs-1.13.3.tar.gz
cd mrbs-code-1.13.3
cp -R web /var/www/mrbs
```

กำหนดค่าเว็บเซิร์ฟเวอร์เพื่อให้ `/var/www/mrbs` เป็นรูทเอกสารแอปพลิเคชันหรือแสดงเป็นเส้นทางเฉพาะ

!!! warning "เผยแพร่เฉพาะไดเรกทอรีแอปพลิเคชัน"

    รุ่นนี้มีสคริปต์ฐานข้อมูลและไฟล์โครงการภายนอก `web/` พวกเขาไม่จำเป็นต้องเข้าถึงได้แบบสาธารณะ

## 2. สร้างฐานข้อมูล

=== "MySQL หรือ MariaDB"

    สร้างฐานข้อมูล จากนั้นโหลดสคีมาที่มาพร้อมกับรีลีส:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    สร้างฐานข้อมูล UTF-8 และโหลดสคีมา PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    ตรวจสอบ `grant.pg.sql` หากบัญชีฐานข้อมูลของแอปพลิเคชันต้องได้รับสิทธิ์อย่างชัดเจน

สคริปต์สคีมาใช้คำนำหน้าตาราง `mrbs_` หากคุณเปลี่ยน `$db_tbl_prefix` ให้ใช้คำนำหน้าเดียวกันนี้กับสคีมาอย่างสม่ำเสมอ

## 3. สร้างการกำหนดค่า

คัดลอกไฟล์ตัวอย่าง:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

แก้ไข `config.inc.php` และตั้งค่าเขตเวลาและการเชื่อมต่อฐานข้อมูลเป็นอย่างน้อย:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
$db_login = "mrbs";
$db_password = "replace-this-password";
$db_tbl_prefix = "mrbs_";
```

สำหรับ PostgreSQL ให้ใช้:

```php
$dbsys = "pgsql";
```

ทำให้ `config.inc.php` สามารถอ่านได้โดยบัญชีเว็บเซิร์ฟเวอร์และผู้ดูแลระบบที่เชื่อถือได้เท่านั้น เนื่องจากมีข้อมูลรับรอง

เมื่อใช้ `db` ให้กำหนด URL สาธารณะแบบเต็มรวมโปรโตคอล โฮสต์ และเส้นทางใน `$url_base` เพื่อรีเซ็ตรหัสผ่าน มิฉะนั้นลิงก์จะถูกซ่อนและคำขอจะกลับไปยังหน้าเข้าสู่ระบบ

## 4. เปิด MRBS

ไปที่ URL ที่กำหนดค่าไว้ เช่น:

```text
https://rooms.example.org/
```

ด้วยวิธีการตรวจสอบสิทธิ์เริ่มต้น `db` MRBS จะแจ้งให้คุณสร้างผู้ดูแลระบบคนแรก ต่อด้วย [การตั้งค่าครั้งแรก](first-setup.md).

## ความเป็นเจ้าของการกำหนดค่า

ห้ามแก้ไข `systemdefaults.inc.php` หรือ `areadefaults.inc.php` คัดลอกเฉพาะการตั้งค่าที่คุณต้องการแทนที่ลงใน `config.inc.php`

การแยกนี้มีความสำคัญระหว่างการอัพเกรด:

- `systemdefaults.inc.php` มีค่าเริ่มต้นของแอปพลิเคชัน
- `areadefaults.inc.php` มีค่าเริ่มต้นสำหรับพื้นที่ที่สร้างขึ้นใหม่
- `config.inc.php` มีการแทนที่เฉพาะการติดตั้งของคุณ
