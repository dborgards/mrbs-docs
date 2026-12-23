# Keamanan

Keamanan bergantung pada server web, PHP, database, konfigurasi MRBS, dan penyedia identitas yang dipilih.

## Selalu perbarui perangkat lunak

- **1.14.2** · MRBS mengabaikan kunci penandatanganan lama yang diketahui umum dan secara bawaan mengikat sesi berbasis cookie ke alamat IP klien.
- **1.14.1** · MRBS memblokir pengalihan ke situs lain melalui tautan masuk yang dimanipulasi.
- **1.14.0** · Versi ini memperbaiki celah XSS pada pesan impor kalender dan tampilan cetak DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Hapus semua salinan lama `checklang.php` dari direktori web.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [Catatan rilis MRBS 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Simpan PHP, database, server web, dan sistem operasi dalam siklus hidup vendor yang didukung.

## Lindungi konfigurasi dan transmisi data

- Sajikan MRBS di atas HTTPS.
- Batasi akses ke `config.inc.php`.
- Jauhkan database, SMTP, LDAP, dan kredensial API di luar kendali sumber.
- Verifikasi TLS rekan dan nama host.
- Putar kredensial setelah dugaan paparan.

## Hak istimewa basis data

Gunakan akun basis data khusus untuk pengoperasian aplikasi. Berikan hanya hak istimewa yang diperlukan aplikasi. Jika memungkinkan, gunakan akun terpisah yang dapat mengubah skema saat peningkatan.

Cadangan berisi data pemesanan dan pengguna serta memerlukan perlindungan yang sama seperti database produksi.

## Akses publik

Tinjau perilaku keluar secara eksplisit:

- visibilitas detail pemesanan;
- pemesanan pribadi;
- pencarian dan laporan publik;
- mode kios;
- ekspor kalender; dan
- nama pendaftaran.

Gunakan `$auth['deny_public_access']` ketika semua akses memerlukan satu sesi.

## File instalasi

Jangan memaparkan utilitas pengujian, skrip SQL, cadangan, log, atau salinan konfigurasi melalui server web. File seperti `testdata.php` ditujukan untuk pengujian dan tidak boleh diakses publik.

## Pencatatan

Catat kesalahan operasional tanpa kredensial atau konten pemesanan pribadi. Pencatatan log kredensial dinonaktifkan secara default dan harus tetap dinonaktifkan:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

Secara bawaan, MRBS menyamarkan nama pengguna, kata sandi, kunci penyetelan ulang kata sandi, dan kunci laporan dalam data GET dan POST di log kesalahan.

## Tinjauan rutin

Tinjau secara teratur:

- akun administrator;
- kontak administrator area dan ruangan;
- kunci laporan publik;
- kredensial rahasia penyedia identitas;
- pemulihan cadangan;
- ketergantungan dan pembaruan rilis; dan
- log web dan aplikasi untuk akses tak terduga.
