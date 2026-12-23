# Menaik taraf

Rancang peningkatan MRBS sebagai aplikasi dan perubahan pangkalan data.

## Sebelum naik taraf

1. Baca nota keluaran untuk setiap versi yang dipalang.
2. Sandarkan pangkalan data dan sahkan bahawa ia boleh dipulihkan.
3. Sandarkan `config.inc.php`, tema tersuai, fail FAQ tapak dan perubahan setempat yang lain.
4. Catatkan PHP, pangkalan data, pengesahan dan konfigurasi mel semasa.
5. Jadualkan tetingkap penyelenggaraan untuk sistem pengeluaran.

!!! warning

    Jangan tulis ganti pemasangan dan anggap perubahan setempat akan bertahan. Bandingkan konfigurasi anda dengan sampel baharu dan gunakan semula penggantian yang disengajakan.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Nota keluaran untuk MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sesi berasaskan kuki](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Jika `$auth['session_cookie']['secret']` tiada, kosong atau masih menggunakan nilai lalai lama, MRBS menjana kunci tandatangan rawak dan menyimpannya dalam pangkalan data. Pengguna perlu log masuk semula.
- Tetapan `$auth['session_cookie']['include_ip']` kini berfungsi. Dengan nilai lalai `true`, pengguna perlu log masuk semula apabila alamat IP berubah. Pilih `false` hanya jika perubahan alamat yang kerap mengganggu akses.

## 1.14.0 → 1.14.1 {#calendar-url}

**Mengimport kalendar melalui URL**

Gunakan URL HTTP atau HTTPS destinasi akhir. Nama hos mesti merujuk kepada alamat IP awam sahaja dan pelayan web mesti dapat menghubungi hos secara langsung. MRBS tidak mengikuti ubah hala.

Muat turun kalendar daripada intranet atau alamat persendirian dan import sebagai fail.

## 1.13.x → 1.14.0

- Alih keluar semua salinan lama `checklang.php` daripada direktori web. Jalankan [`check_language.php`](../admin-guide/text-and-translations.md) pada salinan ujian. Hanya pentadbir yang disenaraikan dalam `$auth['check_language_users']` dibenarkan mengaksesnya.
- Kaedah [`config`](../authentication/index.md) tidak lagi menyertakan akaun contoh. Tetapkan pengguna anda sendiri dalam `$auth['user']` di dalam fail `config.inc.php`.
- Secara lalai, pengesahan [LDAP](../authentication/ldap.md) dengan kata laluan memerlukan LDAPS atau StartTLS. Jika StartTLS gagal, sambungan sentiasa ditolak.
- Secara lalai, [POP3](../authentication/external.md#pop3) dengan USER/PASS memerlukan sambungan yang disulitkan.
- Secara lalai, [SMTP](../admin-guide/email.md) dengan pengesahan memerlukan TLS. Jika `$smtp_settings['secure']` kosong, STARTTLS digunakan.

!!! warning

    Biarkan pengecualian ini dinyahdayakan. Mengaktifkannya boleh mendedahkan kata laluan pada rangkaian.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Bagi `db`, tetapkan `$url_base` kepada URL awam lengkap dengan protokol, hos dan laluan untuk menetapkan semula kata laluan. Jika tidak, pautan disembunyikan dan permintaan kembali ke halaman log masuk.

```php
$url_base = "https://example.org/mrbs";
```

- Bagi `ext` dan `nw`, gunakan tatasusunan untuk argumen yang mengandungi ruang. Rentetan dipisahkan pada ruang kosong walaupun dalam tanda petik.
- Eksport CSV menambah tanda petik tunggal di hadapan teks yang bermula dengan `=`, `+`, `-`, `@`, `TAB`, `CR`. Nombor tidak berubah.
- Alih keluar `$clipped`. Paparan bulanan masih menggunakan `$clipped_month`.

[Program luar](../authentication/external.md) · [Carian dan laporan](../user-guide/search-and-reports.md)

## Gantikan fail aplikasi

Pasang kandungan `web/` dalam direktori baharu. Menulis ganti direktori lama boleh meninggalkan fail yang lapuk.

khususnya:

- mulakan dari `config.inc.php-sample` baharu;
- pindahkan nilai yang diperlukan daripada `config.inc.php` lama;
- memohon semula tema tersuai dan kandungan Soalan Lazim dengan sengaja; dan
- jangan gantikan fail lalai baharu dengan salinan lama.

## Peningkatan pangkalan data

Skema standard kekal pada versi 82. Jangan jalankan semula skrip pemasangan.

MRBS naik taraf menyokong skema sejarah secara automatik apabila aplikasi mula dijalankan. Ia mungkin meminta bukti kelayakan pangkalan data dengan hak untuk mengubah jadual.

Gunakan akaun peningkatan khusus jika akaun aplikasi biasa tidak boleh menukar skema.

## Pengesahan

Semak hos dan laluan pautan dalam e-mel tetapan semula. Tempah bilik dan waktu yang sama serentak dalam dua sesi. Hanya satu tempahan patut berjaya.

Selepas menaik taraf, uji:

- log masuk dan keluar;
- akses pentadbir;
- paparan hari, minggu dan bulan;
- buat, edit dan padam;
- tempahan berulang;
- kelulusan dan pendaftaran jika didayakan;
- carian, laporan dan eksport;
- penghantaran e-mel; dan
- latar belakang atau laluan penyepaduan seperti LDAP, SAML atau log masuk CMS.

Semak halaman pentadbir **Help** untuk versi MRBS dan skema yang dijangkakan.

## Balik semula

Pemulihan semula memerlukan kedua-dua fail aplikasi sebelumnya dan sandaran pangkalan data yang serasi. Memulihkan hanya fail boleh meninggalkan aplikasi lama disambungkan ke skema yang lebih baharu.