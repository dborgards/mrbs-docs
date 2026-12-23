# Nota keluaran untuk MRBS 1.14.2

[Menaik taraf](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sesi berasaskan kuki](../operations/upgrading.md#cookie-upgrade) · MRBS mengabaikan kunci tandatangan lama yang diketahui umum dan secara lalai mengikat sesi berasaskan kuki pada alamat IP klien.
- Setiap sesi berasaskan kuki mengekalkan masa tamatnya sendiri. Penyimpanan sesi tidak lagi menambah baris dalam jadual `variables`.
- [Multisite](../operations/multisite.md) · Masukkan satu nama direktori untuk `site`. MRBS mengembalikan HTTP 403 untuk `.`, `..` atau nama yang mengandungi `/`, `\` atau bait nol.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Secara lalai, MRBS menyembunyikan nama pengguna, kata laluan, kunci penetapan semula kata laluan dan kunci laporan dalam data GET dan POST dalam log ralat.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Mengimport kalendar melalui URL](../operations/upgrading.md#calendar-url) · Gunakan URL HTTP atau HTTPS destinasi akhir. Nama hos mesti merujuk kepada alamat IP awam sahaja dan pelayan web mesti dapat menghubungi hos secara langsung. MRBS tidak mengikuti ubah hala.
- MRBS menyekat ubah hala ke laman lain melalui pautan log masuk yang diubah suai.
- Pentadbir pengguna tidak boleh mengedit akaun dengan tahap akses yang lebih tinggi daripada tahap mereka sendiri.
- MRBS menyemak kebenaran untuk mengedit tempahan asal sebelum menghantar butiran melalui e-mel. Jika perubahan dibatalkan, pemberitahuan yang menunggu untuk dihantar akan dibuang.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Mesej import tentang kawasan baharu, bilik baharu dan bilangan acara kini menggunakan MessageFormatter. Sintaks apostrof ICU juga berfungsi tanpa `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Versi ini membetulkan kelemahan XSS dalam mesej import kalendar dan paparan cetakan DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Kaedah [`config`](../authentication/index.md) tidak lagi menyertakan akaun contoh. Tetapkan pengguna anda sendiri dalam `$auth['user']` di dalam fail `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Secara lalai, pengesahan [LDAP](../authentication/ldap.md) dengan kata laluan memerlukan LDAPS atau StartTLS. Jika StartTLS gagal, sambungan sentiasa ditolak.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- Secara lalai, [POP3](../authentication/external.md#pop3) dengan USER/PASS memerlukan sambungan yang disulitkan.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Secara lalai, [SMTP](../admin-guide/email.md) dengan pengesahan memerlukan TLS. Jika `$smtp_settings['secure']` kosong, STARTTLS digunakan.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Alih keluar semua salinan lama `checklang.php` daripada direktori web. Jalankan [`check_language.php`](../admin-guide/text-and-translations.md) pada salinan ujian. Hanya pentadbir yang disenaraikan dalam `$auth['check_language_users']` dibenarkan mengaksesnya.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Mesej tentang had tempahan, bilangan pendaftar dan penetapan semula kata laluan kini menggunakan MessageFormatter. Corak `sprintf` lama dalam `$vocab_override` masih berfungsi tetapi mencetuskan amaran sintaks lapuk apabila menerima nilai bernama.
- Simpan `$db_login` dan `$db_password` dalam fail di luar direktori akar web. Muatkan fail itu daripada [`config.inc.php`](../admin-guide/config-file.md) menggunakan laluan mutlak.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Semasa mengimport kalendar, MRBS mengekod nama fail sebelum dipaparkan untuk mencegah XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Transaksi pangkalan data menghalang permintaan serentak daripada menempah bilik yang sama dua kali pada waktu yang sama.
- Borang menyemak semula tempoh maksimum apabila jenis tempahan berubah. Tetapkan pengecualian secara berasingan bagi waktu dan tempoh.
- Nama bilik boleh ditukar semula dengan PostgreSQL. Ralat kawasan memaparkan aksara khas dengan betul. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Bagi `ext` dan `nw`, gunakan tatasusunan untuk argumen yang mengandungi ruang. Rentetan dipisahkan pada ruang kosong walaupun dalam tanda petik.
- Alih keluar `$clipped`. Paparan bulanan masih menggunakan `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Kekalkan penanda penggantian](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Bagi `db`, tetapkan `$url_base` kepada URL awam lengkap dengan protokol, hos dan laluan untuk menetapkan semula kata laluan. Jika tidak, pautan disembunyikan dan permintaan kembali ke halaman log masuk. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Eksport CSV menambah tanda petik tunggal di hadapan teks yang bermula dengan `=`, `+`, `-`, `@`, `TAB`, `CR`. Nombor tidak berubah. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Hanya pentadbir tempahan boleh meminta maklumat lanjut. Pengguna biasa hanya boleh menghantar peringatan untuk tempahan sendiri. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
