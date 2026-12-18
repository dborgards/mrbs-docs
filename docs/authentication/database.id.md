# Autentikasi basis data

Metode default `db` menyimpan pengguna, hash kata sandi, kolom profil, dan tingkat akses di database MRBS.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Administrator awal

Pada instalasi kosong, MRBS meminta akun administrator pertama. Setelah itu, administrator mengelola pengguna melalui antarmuka web.

## Administrasi pengguna

Autentikasi basis data mendukung:

- pembuatan dan penghapusan pengguna;
- tingkat akses administrator;
- perubahan dan pengaturan ulang kata sandi;
- bidang profil seperti nama tampilan dan email; dan
- perlindungan bidang yang dipilih dari pengeditan pengguna.

Bidang yang dilindungi default adalah:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

Aktifkan opsi ini untuk mewajibkan alamat email unik. Periksa duplikat terlebih dahulu.

```php
$auth['db']['unique_email'] = true;
```

## Penyetelan ulang kata sandi

Untuk `db`, atur `$url_base` ke URL publik lengkap dengan protokol, host, dan jalur agar pengguna dapat mengatur ulang kata sandi. Jika tidak, tautan disembunyikan dan permintaan kembali ke halaman masuk.

```php
$url_base = "https://example.org/mrbs";
```

Penyetelan ulang kata sandi bergantung pada alamat email pengguna yang valid dan email keluar yang dikonfigurasi dengan benar. Kunci reset memiliki masa pakai terbatas:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Uji seluruh alur penyetelan ulang sebelum mengandalkannya untuk pemulihan akun.

## Penghapusan pengguna

MRBS dapat mencegah penghapusan pengguna yang direferensikan oleh pemesanan:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Hal ini dapat menjaga integritas atribusi dan pelaporan. Putuskan apakah kebijakan retensi dan privasi Anda mendukung pelestarian catatan akun atau penghapusan data pribadi.

## Panduan operasional

- Berikan setiap orang akun individual.
- Jangan bagikan kredensial administrator.
- Lindungi pengiriman email yang digunakan untuk mengatur ulang kata sandi.
- Tinjau akun administrator secara teratur.
- Cadangkan database karena berisi penyimpanan identitas lengkap.