# Instalasi

Instalasi MRBS memiliki tiga bagian: file aplikasi, tabel database, dan konfigurasi situs.

## 1. Instal file aplikasi

Unduh rilis MRBS 1.13.3 dan ekstrak di luar direktori publik server web. Publikasikan isi direktori `web/` pada URL tempat MRBS akan tersedia.

Misalnya:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.13.3.tar.gz -o mrbs-1.13.3.tar.gz
tar -xzf mrbs-1.13.3.tar.gz
cd mrbs-code-1.13.3
cp -R web /var/www/mrbs
```

Konfigurasikan server web sehingga `/var/www/mrbs` menjadi root dokumen aplikasi atau diekspos sebagai jalur khusus.

!!! warning "Publikasikan hanya direktori aplikasi"

    Rilis ini berisi skrip database dan file proyek di luar `web/`. Mereka tidak perlu dapat diakses publik.

## 2. Buat databasenya

=== "MySQL atau MariaDB"

    Buat database, lalu muat skema yang disertakan dengan rilis:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Buat database UTF-8 dan muat skema PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Tinjau `grant.pg.sql` jika akun basis data yang digunakan aplikasi memerlukan izin eksplisit.

Skrip skema menggunakan awalan tabel `mrbs_`. Jika Anda mengubah `$db_tbl_prefix`, terapkan awalan yang sama secara konsisten pada skema.

## 3. Buat konfigurasi

Salin file contoh:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Edit `config.inc.php` dan atur setidaknya zona waktu dan koneksi database:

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

Untuk PostgreSQL, gunakan:

```php
$dbsys = "pgsql";
```

Jaga agar `config.inc.php` hanya dapat dibaca oleh akun server web dan administrator tepercaya karena berisi kredensial.

Untuk `db`, atur `$url_base` ke URL publik lengkap dengan protokol, host, dan jalur agar pengguna dapat mengatur ulang kata sandi. Jika tidak, tautan disembunyikan dan permintaan kembali ke halaman masuk.

## 4. Buka MRBS

Kunjungi URL yang dikonfigurasi, misalnya:

```text
https://rooms.example.org/
```

Dengan metode autentikasi default `db`, MRBS meminta Anda untuk membuat administrator pertama. Lanjutkan dengan [Pengaturan pertama](first-setup.md).

## Tanggung jawab atas konfigurasi

Jangan edit `systemdefaults.inc.php` atau `areadefaults.inc.php`. Salin hanya pengaturan yang perlu Anda timpa ke `config.inc.php`.

Pemisahan ini penting selama peningkatan:

- `systemdefaults.inc.php` berisi default aplikasi;
- `areadefaults.inc.php` berisi default untuk area yang baru dibuat;
- `config.inc.php` berisi penggantian khusus instalasi Anda.
