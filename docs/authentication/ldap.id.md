# LDAP otentikasi

Otentikasi LDAP memverifikasi MRBS pengguna terhadap direktori LDAP seperti OpenLDAP atau Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Ekstensi PHP LDAP harus diinstal.

## Pengaturan koneksi

Konfigurasikan server direktori, versi protokol, keamanan transportasi, nama dasar yang dibedakan, dan filter pencarian di `config.inc.php`. Salin pengaturan LDAP yang relevan dari `systemdefaults.inc.php` sebelum mengubahnya.

Lebih suka transportasi terenkripsi:

- LDAPS jika didukung; atau
- LDAP dengan StartTLS.

Instal dan verifikasi rantai sertifikat server direktori. Jangan nonaktifkan verifikasi untuk mengatasi masalah sertifikat.

## Pencarian pengguna

Nama login ditemukan menggunakan atribut dan filter pengguna yang dikonfigurasi. Tata letak direktori berbeda, jadi ujilah dengan:

- pengguna biasa;
- seorang administrator;
- pengguna di luar unit organisasi yang diizinkan;
- akun yang dinonaktifkan; Dan
- nama pengguna yang berisi karakter non-ASCII yang valid, jika berlaku.

## Grup dan administrator

MRBS dapat menggunakan atribut direktori dan keanggotaan grup untuk mengidentifikasi atau mendeskripsikan pengguna. Pastikan perilaku grup bersarang cocok dengan direktori Anda dan dokumentasikan grup mana yang memberikan administrasi MRBS.

## Pemetaan atribut

Pemetaan opsional dapat mengambil alamat email dan nama tampilan:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Nama atribut dan format yang dikembalikan bervariasi antara LDAP implementasi.

## Memecahkan masalah dengan aman

LDAP opsi debug dapat mengekspos detail direktori. Aktifkan hanya untuk pengujian terbatas, batasi akses ke output, dan nonaktifkan segera setelahnya.

Jika login gagal, periksa transportasi dan sertifikat sebelum mengubah filter pencarian atau kredensial.