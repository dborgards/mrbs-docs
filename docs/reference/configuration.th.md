# การอ้างอิงการกำหนดค่า

หน้านี้เชื่อมโยงงานทั่วไปกับกลุ่มการตั้งค่าที่เกี่ยวข้องใน MRBS 1.14.2 ค่าเริ่มต้นอย่างเป็นทางการและคำอธิบายโดยละเอียดอยู่ใน `web/systemdefaults.inc.php` และ `web/areadefaults.inc.php` ของรุ่น 1.14.2

## การตั้งค่าหลัก

| งาน | การตั้งค่า |
| --- | --- |
| ตั้งค่าเขตเวลาการติดตั้ง | `$timezone` |
| เลือก MySQL หรือ PostgreSQL | `$dbsys` |
| กำหนดค่าการเข้าถึงฐานข้อมูล | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| เปลี่ยนคำนำหน้าตาราง | `$db_tbl_prefix` |
| ตั้งค่าลักษณะการทำงานของ URL พื้นฐาน | `$url_base` และการตั้งค่า URL ที่เกี่ยวข้อง |
| เปิดใช้งานหลายไซต์ | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[รีเซ็ตรหัสผ่าน](../authentication/database.md)

เมื่อใช้ `db` ให้กำหนด URL สาธารณะแบบเต็มรวมโปรโตคอล โฮสต์ และเส้นทางใน `$url_base` เพื่อรีเซ็ตรหัสผ่าน มิฉะนั้นลิงก์จะถูกซ่อนและคำขอจะกลับไปยังหน้าเข้าสู่ระบบ

## ปฏิทินและการแสดงผล

| งาน | การตั้งค่า |
| --- | --- |
| มุมมองเริ่มต้น | `$default_view` |
| เริ่มต้นสัปดาห์ | `$weekstarts` |
| ทำงานวันธรรมดา | `$weekdays` |
| ปฏิทินขนาดเล็ก | `$display_mincals` |
| ไทม์ไลน์ | `$show_timeline` |
| รูปแบบวันที่และเวลา | `$datetime_formats` |
| โหมดคีออสก์ | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

นำ `$clipped` ออก มุมมองรายเดือนยังคงใช้ `$clipped_month`

## การรับรองความถูกต้องและการเข้าถึง

| งาน | การตั้งค่า |
| --- | --- |
| เลือกการรับรองความถูกต้อง | `$auth["type"]` |
| เลือกวิธีเซสชัน | `$auth["session"]` |
| ปฏิเสธการเข้าถึงเมื่อออกจากระบบ | `$auth['deny_public_access']` |
| จำกัดการจองไว้เฉพาะผู้ดูแลระบบ | `$auth['only_admin_can_book']` |
| กำหนดให้ผู้ดูแลระบบปฏิบัติตามนโยบาย | `$auth['admin_must_obey_policies']` |
| กำหนดค่า LDAP | `$ldap_*` การตั้งค่า |
| กำหนดค่า SAML | `$auth['saml']` การตั้งค่า |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · รีเซ็ตรหัสผ่าน | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

คำขอแรกหลังจาก 24 ชั่วโมงจะรีเฟรชโปรไฟล์ ตั้งช่วงเวลาเป็น 0 เพื่อปิดการรีเฟรช เมื่อใช้ตัวจัดการภายในของ PHP ระบบ MRBS จะไม่เข้ารหัสข้อมูลเซสชัน

## อีเมล

| งาน | การตั้งค่า |
| --- | --- |
| เลือกวิธีส่งอีเมล | `$mail_settings['admin_backend']` |
| ผู้ส่ง | `$mail_settings['from']` |
| ผู้รับเริ่มต้น | `$mail_settings['recipients']` |
| กิจกรรมการจอง | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP การเชื่อมต่อ | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| แนบ iCalendar | `$mail_settings['icalendar']` |

## รายงานและส่งออก

| งาน | การตั้งค่า |
| --- | --- |
| ช่วงรายงานเริ่มต้น | `$default_report_days` |
| ตัวคั่น CSV และการเข้ารหัส | `$csv_*` การตั้งค่า |
| คีย์รายงานสาธารณะ | `$report_keys_enabled`, `$report_keys` |
| พื้นที่ส่วนกลาง/ห้องที่อนุญาต | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## ค่าเริ่มต้นของพื้นที่

`web/areadefaults.inc.php` มีค่าเริ่มต้นพื้นที่ใหม่สำหรับ:

- โหมดเวลาหรือช่วงเวลา
- ความละเอียดและเวลาทำการ
- การจำกัดล่วงหน้าและระยะเวลา
- ขีดจำกัดการใช้งาน
- ความเป็นส่วนตัว;
- การอนุมัติ การแจ้งเตือน และการยืนยัน
- การลงทะเบียน; และ
- ประเภทการจอง

กำหนดค่าพื้นที่ที่มีอยู่ผ่านทางเว็บอินเตอร์เฟส

[นโยบายการจอง](../admin-guide/booking-policies.md) · `$exempt_types`
