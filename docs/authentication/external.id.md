# Penyedia identitas eksternal

MRBS 1.14.2 dapat berintegrasi dengan beberapa sistem identitas yang ada. Lebih suka metode yang sudah dioperasikan dan didukung oleh organisasi Anda.

## KAS

Konfigurasikan host CAS, port, dan konteks, serta sediakan jalur sertifikat CA tepercaya.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Tetap aktifkan validasi server dalam produksi.

## SAML

Dukungan SAML menggunakan instalasi SimpleSAMLphp yang sudah ada. Konfigurasikan jalur absolut, sumber autentikasi, dan pemetaan atributnya:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Petakan identitas unik yang tidak dapat diubah ke nama pengguna MRBS. Uji ketidakhadiran dan perubahan atribut serta jalur yang berhasil.

## WordPress dan Joomla

Metode ini memuat CMS di sekitarnya dan menggunakan kembali akun dan perannya. Konfigurasikan jalur instalasi relatif dan petakan peran pengguna dan administrator secara eksplisit.

Peningkatan ke CMS dapat memengaruhi perilaku integrasi. Uji login MRBS setelah setiap peningkatan CMS.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

Integrasi Wix menggunakan kunci API situs dan lencana atau informasi profil. Jauhkan kredensial API dari repositori dan gunakan izin sesempit yang tersedia.

## Basis data eksternal

`db_ext` membaca pengguna dari database SQL terpisah. Konfigurasikan akun database read-only khusus jika memungkinkan dan pilih format kata sandi yang benar.

## Program eksternal

Metode `ext` meneruskan pekerjaan autentikasi ke executable yang dikonfigurasi. Perlakukan program dan setiap argumen sebagai hal yang sensitif terhadap keamanan. Hindari interpolasi shell, batasi izin sistem file, dan jangan pernah mencatat kata sandi.

Untuk `ext` dan `nw`, gunakan larik untuk argumen yang berisi spasi. String dipisah pada spasi meskipun diapit tanda kutip.

**`ext`**

```php
$auth['type'] = 'ext';
$auth['prog'] = '/usr/local/bin/check-user';
$auth['params'] = ['/etc/room service/users', '#USERNAME#', '#PASSWORD#'];
```

**`nw`** · `-S … -U username` · STDIN (`password`)

```php
$auth['type'] = 'nw';
$auth['prog'] = '/usr/local/bin/check-netware';
$auth['params'] = ['Server A'];
```

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## POP3

Secara default, POP3 dengan USER/PASS memerlukan koneksi terenkripsi.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Daftar periksa peluncuran

- Verifikasi penyedia identitas TLS.
- Administrator peta secara eksplisit.
- Uji logout dan berakhirnya sesi.
- Uji pengguna yang dinonaktifkan dan dihapus.
- Tentukan perilaku selama waktu henti penyedia.
- Simpan prosedur pemulihan untuk kesalahan konfigurasi.