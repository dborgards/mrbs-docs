# Pemasangan

Pemasangan MRBS mempunyai tiga bahagian: fail aplikasi, jadual pangkalan data dan konfigurasi tapak.

## 1. Pasang fail aplikasi

Muat turun keluaran MRBS 1.14.0 dan buka bungkusannya di luar direktori awam pelayan web. Terbitkan kandungan direktori `web/`nya di URL di mana MRBS sepatutnya tersedia.

Contohnya:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Konfigurasikan pelayan web supaya `/var/www/mrbs` ialah akar dokumen aplikasi atau didedahkan sebagai laluan khusus.

!!! warning "Terbitkan hanya direktori aplikasi"

    Keluaran mengandungi skrip pangkalan data dan fail projek di luar `web/`. Mereka tidak perlu boleh diakses secara umum.

## 2. Buat pangkalan data

=== "MySQL atau MariaDB"

    Cipta pangkalan data, kemudian muatkan skema yang dibekalkan dengan keluaran:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Cipta pangkalan data UTF-8 dan muatkan skema PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Semak `grant.pg.sql` jika akaun pangkalan data aplikasi memerlukan kebenaran eksplisit.

Skrip skema menggunakan awalan jadual `mrbs_`. Jika anda menukar `$db_tbl_prefix`, gunakan awalan yang sama secara konsisten pada skema.

## 3. Buat konfigurasi

Salin fail sampel:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Edit `config.inc.php` dan tetapkan sekurang-kurangnya zon waktu dan sambungan pangkalan data:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Simpan `$db_login` dan `$db_password` dalam fail di luar direktori akar web. Muatkan fail itu daripada `config.inc.php` menggunakan laluan mutlak.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Untuk PostgreSQL, gunakan:

```php
$dbsys = "pgsql";
```

Benarkan hanya akaun pelayan web dan pentadbir yang dipercayai membaca kedua-dua fail.

Bagi `db`, tetapkan `$url_base` kepada URL awam lengkap dengan protokol, hos dan laluan untuk menetapkan semula kata laluan. Jika tidak, pautan disembunyikan dan permintaan kembali ke halaman log masuk.

## 4. Buka MRBS

Lawati URL yang ditetapkan, sebagai contoh:

```text
https://rooms.example.org/
```

Dengan kaedah pengesahan lalai `db`, MRBS menggesa anda untuk mencipta pentadbir pertama. Teruskan dengan [Persediaan pertama](first-setup.md).

## Pemilikan konfigurasi

Jangan edit `systemdefaults.inc.php` atau `areadefaults.inc.php`. Salin hanya tetapan yang perlu anda ganti ke dalam `config.inc.php`.

Pemisahan ini penting semasa naik taraf:

- `systemdefaults.inc.php` mengandungi lalai aplikasi;
- `areadefaults.inc.php` mengandungi lalai untuk lokasi yang baru dibuat;
- `config.inc.php` mengandungi penggantian khusus pemasangan anda.