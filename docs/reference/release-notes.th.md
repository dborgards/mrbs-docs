# MRBS 1.14.2 บันทึกประจำรุ่น

[กำลังอัปเกรด](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [เซสชันที่ใช้คุกกี้](../operations/upgrading.md#cookie-upgrade) · MRBS เลิกใช้กุญแจลงนามเดิมที่รู้กันทั่วไป และผูกเซสชันที่ใช้คุกกี้กับที่อยู่ IP ของไคลเอนต์โดยค่าเริ่มต้น
- แต่ละเซสชันที่ใช้คุกกี้มีเวลาหมดอายุของตัวเอง การบันทึกเซสชันจะไม่เพิ่มแถวในตาราง `variables` อีกต่อไป
- [Multisite](../operations/multisite.md) · ระบุชื่อไดเรกทอรีเพียงชื่อเดียวใน `site` หากใช้ `.`, `..` หรือชื่อที่มี `/`, `\` หรือไบต์ศูนย์ MRBS จะตอบกลับด้วย HTTP 403
- [`$auth['log_credentials']`](../operations/security.md#credentials) · โดยค่าเริ่มต้น MRBS จะปกปิดชื่อผู้ใช้ รหัสผ่าน คีย์รีเซ็ตรหัสผ่าน และคีย์รายงานในข้อมูล GET และ POST ที่บันทึกในบันทึกข้อผิดพลาด

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [นำเข้าปฏิทินผ่าน URL](../operations/upgrading.md#calendar-url) · ใช้ URL ปลายทางสุดท้ายที่เป็น HTTP หรือ HTTPS ชื่อโฮสต์ต้องชี้ไปยังที่อยู่ IP สาธารณะเท่านั้น และเว็บเซิร์ฟเวอร์ต้องเชื่อมต่อกับโฮสต์ได้โดยตรง MRBS จะไม่ตามการเปลี่ยนเส้นทาง
- MRBS ป้องกันการเปลี่ยนเส้นทางไปยังเว็บไซต์อื่นผ่านลิงก์เข้าสู่ระบบที่ถูกดัดแปลง
- ผู้ดูแลบัญชีผู้ใช้ไม่สามารถแก้ไขบัญชีที่มีระดับสิทธิ์สูงกว่าตนเองได้
- MRBS ตรวจสอบสิทธิ์ในการแก้ไขการจองเดิมก่อนส่งรายละเอียดทางอีเมล หากย้อนกลับการแก้ไข ระบบจะทิ้งการแจ้งเตือนที่รอส่ง
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · ข้อความนำเข้าเกี่ยวกับพื้นที่ใหม่ ห้องใหม่ และจำนวนกิจกรรมใช้ MessageFormatter แล้ว ไวยากรณ์อัญประกาศเดี่ยวของ ICU ใช้ได้แม้ไม่มี `intl`

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- รุ่นนี้แก้ไขช่องโหว่ XSS ในข้อความระหว่างนำเข้าปฏิทินและในมุมมองการพิมพ์ของ DataTables
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- วิธี [`config`](../authentication/index.md) ไม่มีบัญชีตัวอย่างอีกต่อไป ให้กำหนดผู้ใช้ของคุณเองใน `$auth['user']` ในไฟล์ `config.inc.php`
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- โดยค่าเริ่มต้น การยืนยันตัวตน [LDAP](../authentication/ldap.md) ด้วยรหัสผ่านต้องใช้ LDAPS หรือ StartTLS หาก StartTLS ล้มเหลว ระบบจะปฏิเสธการเชื่อมต่อเสมอ
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- โดยค่าเริ่มต้น [POP3](../authentication/external.md#pop3) แบบ USER/PASS ต้องใช้การเชื่อมต่อที่เข้ารหัส
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- โดยค่าเริ่มต้น [SMTP](../admin-guide/email.md) ที่มีการยืนยันตัวตนต้องใช้ TLS หาก `$smtp_settings['secure']` ว่าง ระบบจะใช้ STARTTLS
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- ลบสำเนาเก่าทั้งหมดของ `checklang.php` ออกจากไดเรกทอรีเว็บ เรียกใช้ [`check_language.php`](../admin-guide/text-and-translations.md) ในสำเนาสำหรับทดสอบ เฉพาะผู้ดูแลระบบที่มีชื่ออยู่ใน `$auth['check_language_users']` เท่านั้นที่เข้าถึงได้
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- ข้อความเกี่ยวกับขีดจำกัดการจอง จำนวนผู้ลงทะเบียน และการรีเซ็ตรหัสผ่านใช้ MessageFormatter แล้ว รูปแบบ `sprintf` เดิมใน `$vocab_override` ยังใช้งานได้ แต่จะแสดงคำเตือนว่าเลิกแนะนำให้ใช้รูปแบบนี้เมื่อส่งค่าที่มีชื่อ
- เก็บ `$db_login` และ `$db_password` ไว้ในไฟล์นอกไดเรกทอรีรากของเว็บ แล้วโหลดไฟล์จาก [`config.inc.php`](../admin-guide/config-file.md) โดยใช้เส้นทางแบบเต็ม
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- เมื่อนำเข้าปฏิทิน MRBS จะเข้ารหัสอักขระพิเศษในชื่อไฟล์ก่อนแสดงเพื่อป้องกัน XSS [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- ธุรกรรมฐานข้อมูลป้องกันไม่ให้คำขอพร้อมกันจองห้องเดียวกันในเวลาเดียวกันซ้ำ
- เมื่อเปลี่ยนประเภทการจอง แบบฟอร์มจะตรวจสอบระยะเวลาสูงสุดอีกครั้ง กำหนดข้อยกเว้นสำหรับเวลาและคาบแยกกัน
- เปลี่ยนชื่อห้องใน PostgreSQL ได้อีกครั้ง และข้อความผิดพลาดของพื้นที่แสดงอักขระพิเศษได้ถูกต้อง [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- สำหรับ `ext` และ `nw` ให้ส่งอาร์กิวเมนต์ที่มีช่องว่างเป็นอาร์เรย์ สตริงจะแยกตามช่องว่างแม้จะอยู่ในเครื่องหมายคำพูด
- นำ `$clipped` ออก มุมมองรายเดือนยังคงใช้ `$clipped_month`

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [เก็บรักษาเครื่องหมายทดแทน](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- เมื่อใช้ `db` ให้กำหนด URL สาธารณะแบบเต็มรวมโปรโตคอล โฮสต์ และเส้นทางใน `$url_base` เพื่อรีเซ็ตรหัสผ่าน มิฉะนั้นลิงก์จะถูกซ่อนและคำขอจะกลับไปยังหน้าเข้าสู่ระบบ [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- การส่งออก CSV จะเติมเครื่องหมายอัญประกาศเดี่ยวหน้าข้อความที่ขึ้นต้นด้วย `=`, `+`, `-`, `@`, `TAB`, `CR` ค่าตัวเลขไม่เปลี่ยนแปลง [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- เฉพาะผู้ดูแลการจองเท่านั้นที่ขอข้อมูลเพิ่มเติมได้ ผู้ใช้ทั่วไปส่งการเตือนสำหรับการจองของตนเองได้เท่านั้น [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
