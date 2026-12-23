# Teks dan terjemahan

MRBS memisahkan kosakata aplikasi, kata-kata khusus situs, halaman Bantuan, dan manual MkDocs ini. Pilih lapisan yang benar agar peningkatan tetap dapat dikelola.

| Tugas | Lokasi yang benar |
| --- | --- |
| Ganti nama label untuk satu instalasi | `$vocab_override` di `config.inc.php` |
| Tambahkan atau tingkatkan bahasa UI MRBS | `web/lang/lang.<language>` |
| Terjemahkan atau sesuaikan halaman Bantuan dalam aplikasi | `web/site_faq/site_faq_<language>.html` |
| Terjemahkan manual ini | File dengan akhiran bahasa di bawah `docs/` |

## Ganti kata-kata untuk satu situs

Jangan mengedit file bahasa yang dikirimkan hanya untuk mengganti nama “Ruangan” atau mengubah judul situs. Temukan token di `web/lang/lang.en`, lalu ganti:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Urutan indeks selalu bahasa, lalu token: `$vocab_override[LANG][TOKEN]`.

Token yang ditentukan situs yang berguna meliputi:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Token bidang khusus dijelaskan di [Bidang khusus](custom-fields.md). Deskripsi jenis pemesanan menggunakan `type.X`, dengan `X` adalah kode jenis yang dikonfigurasi.

Penggantian dapat bertahan dalam pemutakhiran karena berada dalam konfigurasi situs. Periksa kembali maknanya jika rilis mengubah token asli atau konteksnya.

## Pertahankan penanda format

String bahasa dapat berisi penanda `printf` seperti `%s`, `%d`, atau bentuk posisi seperti `%1$d`. Pertahankan setiap penanda dan jenisnya. Terjemahan hanya boleh menyusun ulang argumen dengan bentuk posisional.

Pertahankan juga fragmen HTML yang disengaja, semantik tanda baca, dan spasi di sekitarnya. Uji string dengan jumlah nol, satu, dan banyak jika memungkinkan.

Gunakan MessageFormatter dengan `other` untuk bentuk jamak. Tanpa `intl`, hanya tersedia `one` untuk 1 dan `other`.

Pesan tentang batas pemesanan, jumlah pendaftar, dan pengaturan ulang kata sandi kini menggunakan MessageFormatter. Pola `sprintf` lama di `$vocab_override` tetap berfungsi, tetapi memicu peringatan sintaks usang saat menerima nilai bernama.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Pesan impor untuk area baru, ruangan baru, dan jumlah acara kini menggunakan MessageFormatter. Sintaks apostrof ICU juga berfungsi tanpa `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Pilih bahasa antarmuka

Secara default, MRBS memilih bahasa dari browser:

```php
$disable_automatic_language_changing = false;
```

Untuk memaksa satu bahasa:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Token harus cocok dengan file `web/lang/lang.*` yang tersedia. Pemilihan lokal untuk tanggal dan waktu dapat diganti secara terpisah:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` juga harus didukung oleh sistem operasi server. `$cli_language` mengontrol perintah yang dijalankan di luar browser. Untuk diagnosis, `$language_debug = true` menulis informasi bahasa dan lokal ke log kesalahan; nonaktifkan lagi setelah pemecahan masalah.

## Tambahkan atau pertahankan bahasa aplikasi

File bahasa Inggris adalah referensi dan cadangan. Untuk membuat bahasa yang tokennya terdeteksi adalah `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Kemudian:

1. Pertahankan baris pembuka PHP dan setiap kunci `$vocab`.
2. Terjemahkan nilai string, bukan nama token.
3. Simpan file sebagai UTF-8.
4. Jangan gunakan entitas HTML kecuali `&nbsp;`; menulis karakter UTF-8 secara langsung.
5. Pertahankan penanda substitusi dan penandaan yang disengaja.
6. Validasi sintaks PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Periksa kelengkapan

Hapus semua salinan lama `checklang.php` dari direktori web.

Jalankan `check_language.php` pada salinan uji. Hanya administrator yang tercantum di `$auth['check_language_users']` yang dapat mengaksesnya.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Pilih bahasa dan simulasikan pembaruan berkas. Periksa kunci duplikat sebelum menyimpan perubahan. Saat pembaruan, berkas asli disimpan sebagai `lang.xx.old`.

## Terjemahkan halaman Bantuan dalam aplikasi

Teks bantuan tidak berasal dari `$vocab`. Itu disimpan secara terpisah:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Pilih akhiran tanpa garis bawah:

```php
$faqfilelang = 'de';
```

Nilai lama seperti `'_de'` diterima untuk kompatibilitas tetapi tidak digunakan lagi. Pengaturannya tidak bergantung pada bahasa browser, jadi ujilah apakah FAQ yang dipilih cocok dengan audiens yang dituju. Pengeditan lokal pada file FAQ yang dikirimkan harus dicatat dan diterapkan kembali atau digabungkan selama peningkatan.

## Terjemahkan manual ini

Situs web dokumentasi menggunakan file sufiks:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Bahasa Inggris menjadi bahasa cadangan dokumentasi. File-file ini tidak memengaruhi antarmuka aplikasi MRBS maupun halaman Bantuan di dalam aplikasi.

## Alur kerja yang aman untuk ditingkatkan

1. Masukkan kata-kata khusus situs di `$vocab_override`.
2. Simpan daftar file bahasa dan FAQ yang dikelola secara lokal.
3. Bandingkan `lang.en` baru dengan versi sebelumnya untuk token yang ditambahkan atau diubah.
4. Jalankan `php -l` pada setiap file bahasa yang diubah.
5. Jalankan `check_language.php` pada instance pengembangan terbatas.
6. Tinjau perubahan FAQ secara terpisah.
7. Uji semua bahasa aktif sebelum penerapan.

## Daftar periksa verifikasi

- Deteksi browser dan default paksa memilih bahasa yang diharapkan.
- Token yang hilang dikembalikan ke bahasa Inggris yang dapat dimengerti.
- Halaman navigasi, formulir, kesalahan, persetujuan, dan administrasi ditampilkan dengan benar.
- `%s`, `%d`, dan penanda posisi menerima nilai yang tepat.
- Tanggal, waktu, hari kerja, dan zona waktu menggunakan lokal yang dimaksud.
- Subjek dan isi email, laporan, ekspor, dan pekerjaan baris perintah menggunakan bahasa yang dimaksudkan.
- Bidang khusus, jenis pemesanan, placeholder, dan pesan validasi diterjemahkan.
- Halaman Bantuan menggunakan file `site_faq` yang diharapkan.
- Log tidak berisi proses debug bahasa yang persisten atau nilai formulir yang sensitif.
