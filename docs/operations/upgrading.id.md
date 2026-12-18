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

## 1.12.x → 1.13.3

[Catatan rilis MRBS 1.13.3](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

Untuk `db`, atur `$url_base` ke URL publik lengkap dengan protokol, host, dan jalur agar pengguna dapat mengatur ulang kata sandi. Jika tidak, tautan disembunyikan dan permintaan kembali ke halaman masuk.

```php
$url_base = "https://example.org/mrbs";
```

- Untuk `ext` dan `nw`, gunakan larik untuk argumen yang berisi spasi. String dipisah pada spasi meskipun diapit tanda kutip.
- Ekspor CSV menambahkan apostrof sebelum teks yang diawali `=`, `+`, `-`, `@`, `TAB`, `CR`. Angka tidak berubah.
- Hapus `$clipped`. Tampilan bulanan tetap menggunakan `$clipped_month`.

[Program eksternal](../authentication/external.md) · [Pencarian dan laporan](../user-guide/search-and-reports.md)

## Ganti file aplikasi

Instal salinan bersih dari rilis baru. Teruskan file khusus situs, bukan file aplikasi lama.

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
