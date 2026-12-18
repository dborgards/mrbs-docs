# MRBS 1.13.3 บันทึกประจำรุ่น

[กำลังอัปเกรด](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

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
