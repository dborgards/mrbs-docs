# Konfigurasi

MRBS memuat default dari aplikasi, lalu menerapkan penggantian khusus instalasi.

## File konfigurasi

| File | Tujuan | Edit secara langsung? |
| --- | --- | --- |
| `config.inc.php` | Pengaturan dan kredensial rahasia khusus situs | Ya |
| `config.inc.php-sample` | Titik awal untuk konfigurasi baru | Salin itu |
| `systemdefaults.inc.php` | Default aplikasi yang terdokumentasi | Tidak |
| `areadefaults.inc.php` | Default untuk area yang baru dibuat | Tidak |

Untuk mengubah pengaturan, salin tugas yang relevan dari file default ke `config.inc.php`, lalu ubah nilai yang disalin.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "Jangan mengekspos konfigurasi"

    `config.inc.php` berisi database dan mungkin kredensial email atau penyedia identitas. Batasi akses file dan jangan pernah melakukan konfigurasi produksi.

## Konfigurasi minimal

Instalasi baru biasanya memerlukan:

```php
$timezone = "Europe/Berlin";

$url_base = "https://example.org/mrbs";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Simpan `$db_login` dan `$db_password` dalam berkas di luar direktori akar web. Muat berkas tersebut dari [`config.inc.php`](../getting-started/installation.md) menggunakan jalur absolut.

[Penyetelan ulang kata sandi](../authentication/database.md) · `db` / `$url_base`

## Default sistem dan area

Default sistem berlaku secara global kecuali diganti. Default area menginisialisasi catatan area baru.

Untuk wilayah yang sudah ada, gunakan antarmuka administrasi. Ini adalah sumber kebingungan yang umum: mengubah default area tidak akan menulis ulang rekaman database yang sudah ada.

## Atur penggantian lokal

Pertahankan penggantian terkait bersama-sama:

```php
/******************
 * Authentication
 ******************/
$auth["type"] = "db";
$auth["session"] = "php";

/********
 * Email
 ********/
$mail_settings['admin_backend'] = 'smtp';
$smtp_settings['host'] = 'mail.example.org';
```

Tambahkan alasan singkat untuk pengaturan yang tidak jelas. Hindari menyalin seluruh file default karena akan membuat peningkatan di masa mendatang lebih sulit untuk ditinjau.

## Terapkan perubahan dengan aman

1. Cadangkan `config.inc.php`.
2. Ubah satu grup pengaturan terkait.
3. Periksa sintaks PHP:

   ```console
   php -l config.inc.php
   ```

4. Uji sebagai administrator, pengguna biasa, dan pengunjung keluar.
5. Jauhkan kredensial dari log, tangkapan layar, dan laporan masalah.

Gunakan [referensi konfigurasi](../reference/configuration.md) untuk menemukan grup pengaturan yang tepat. Untuk alur kerja pengaturan dan pemeliharaan lengkap, lihat [`config.inc.php` secara mendalam](config-file.md).
