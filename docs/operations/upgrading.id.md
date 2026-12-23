# Peningkatan versi

Rencanakan peningkatan MRBS seiring perubahan aplikasi dan basis data.

## Sebelum peningkatan

1. Baca catatan rilis untuk setiap versi yang disilangkan.
2. Cadangkan database dan verifikasi bahwa database dapat dipulihkan.
3. Cadangkan `config.inc.php`, tema khusus, file FAQ situs, dan perubahan lokal lainnya.
4. Catat PHP, database, autentikasi, dan konfigurasi email saat ini.
5. Jadwalkan jendela pemeliharaan untuk sistem produksi.

!!! warning

    Jangan menimpa instalasi dan menganggap perubahan lokal akan bertahan. Bandingkan konfigurasi Anda dengan sampel baru dan terapkan kembali penggantian yang disengaja.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Catatan rilis MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sesi berbasis cookie](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Jika `$auth['session_cookie']['secret']` tidak ditetapkan, kosong, atau masih memakai nilai bawaan lama, MRBS membuat kunci penandatanganan acak dan menyimpannya di basis data. Pengguna harus masuk kembali.
- Pengaturan `$auth['session_cookie']['include_ip']` kini berfungsi. Dengan nilai bawaan `true`, pengguna harus masuk kembali saat alamat IP berubah. Pilih `false` hanya jika alamat yang sering berubah mengganggu akses.

## 1.14.0 → 1.14.1 {#calendar-url}

**Mengimpor kalender melalui URL**

Gunakan URL HTTP atau HTTPS tujuan akhir. Nama host harus mengarah hanya ke alamat IP publik dan server web harus dapat menjangkau host secara langsung. MRBS tidak mengikuti pengalihan.

Jika kalender berada di intranet atau alamat privat, unduh kalender lalu impor sebagai berkas.

## 1.13.x → 1.14.0

- Hapus semua salinan lama `checklang.php` dari direktori web. Jalankan [`check_language.php`](../admin-guide/text-and-translations.md) pada salinan uji. Hanya administrator yang tercantum di `$auth['check_language_users']` yang dapat mengaksesnya.
- Metode [`config`](../authentication/index.md) tidak lagi menyertakan akun contoh. Tentukan pengguna Anda sendiri di `$auth['user']` dalam berkas `config.inc.php`.
- Secara default, autentikasi [LDAP](../authentication/ldap.md) dengan kata sandi memerlukan LDAPS atau StartTLS. Jika StartTLS gagal, koneksi selalu ditolak.
- Secara default, [POP3](../authentication/external.md#pop3) dengan USER/PASS memerlukan koneksi terenkripsi.
- Secara default, [SMTP](../admin-guide/email.md) dengan autentikasi memerlukan TLS. Jika `$smtp_settings['secure']` kosong, STARTTLS digunakan.

!!! warning

    Biarkan pengecualian ini nonaktif. Jika diaktifkan, kata sandi dapat terlihat di jaringan.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Untuk `db`, atur `$url_base` ke URL publik lengkap dengan protokol, host, dan jalur agar pengguna dapat mengatur ulang kata sandi. Jika tidak, tautan disembunyikan dan permintaan kembali ke halaman masuk.

```php
$url_base = "https://example.org/mrbs";
```

- Untuk `ext` dan `nw`, gunakan larik untuk argumen yang berisi spasi. String dipisah pada spasi meskipun diapit tanda kutip.
- Ekspor CSV menambahkan apostrof sebelum teks yang diawali `=`, `+`, `-`, `@`, `TAB`, `CR`. Angka tidak berubah.
- Hapus `$clipped`. Tampilan bulanan tetap menggunakan `$clipped_month`.

[Program eksternal](../authentication/external.md) · [Pencarian dan laporan](../user-guide/search-and-reports.md)

## Ganti file aplikasi

Pasang isi `web/` di direktori baru. Menimpa direktori lama dapat menyisakan berkas usang.

Secara khusus:

- mulai dari `config.inc.php-sample` baru;
- mentransfer nilai yang diperlukan dari `config.inc.php` yang lama;
- menerapkan kembali tema khusus dan konten FAQ dengan sengaja; dan
- jangan ganti file default baru dengan salinan lama.

## Peningkatan basis data

Versi skema standar tetap 82. Jangan menjalankan ulang skrip instalasi.

MRBS meningkatkan skema historis yang didukung secara otomatis saat aplikasi pertama kali dijalankan. Ini mungkin meminta kredensial database dengan hak untuk mengubah tabel.

Gunakan akun peningkatan khusus jika akun operasi normal tidak dapat mengubah skema.

## Verifikasi

Periksa host dan jalur tautan pengaturan ulang di email. Pesan ruangan dan waktu yang sama secara bersamaan dari dua sesi. Hanya satu pemesanan yang boleh berhasil.

Setelah memutakhirkan, uji:

- masuk dan keluar;
- akses administrator;
- tampilan hari, minggu, dan bulan;
- membuat, mengedit, dan menghapus;
- pemesanan berulang;
- persetujuan dan pendaftaran jika diaktifkan;
- pencarian, laporan, dan ekspor;
- pengiriman email; dan
- jalur autentikasi atau integrasi seperti LDAP, SAML, atau login CMS.

Periksa halaman **Help** administrator untuk mengetahui versi MRBS dan skema yang diharapkan.

## Kembalikan

Rollback memerlukan file aplikasi sebelumnya dan cadangan database yang kompatibel. Memulihkan hanya file saja dapat membuat aplikasi lama tetap terhubung ke skema yang lebih baru.
