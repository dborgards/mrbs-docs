# Teks dan terjemahan

MRBS memisahkan perbendaharaan kata aplikasi, perkataan khusus tapak, halaman Bantuan dan manual MkDocs ini. Pilih lapisan yang betul supaya peningkatan kekal terurus.

| Tugasan | Lokasi yang betul |
| --- | --- |
| Namakan semula label untuk satu pemasangan | `$vocab_override` dalam `config.inc.php` |
| Tambah atau tingkatkan bahasa UI MRBS | `web/lang/lang.<language>` |
| Terjemah atau sesuaikan halaman Bantuan dalam aplikasi | `web/site_faq/site_faq_<language>.html` |
| Terjemah manual ini | Fail akhiran bahasa di bawah `docs/` |

## Gantikan perkataan untuk satu tapak

Jangan edit fail bahasa yang dihantar semata-mata untuk menamakan semula "Bilik" atau menukar tajuk tapak. Cari token dalam `web/lang/lang.en`, kemudian gantikannya:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Susunan indeks sentiasa bahasa, kemudian token: `$vocab_override[LANG][TOKEN]`.

Token yang ditakrifkan tapak berguna termasuk:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Token medan tersuai diterangkan dalam [Medan tersuai](custom-fields.md). Penerangan jenis tempahan menggunakan `type.X`, dengan `X` ialah kod jenis yang ditetapkan.

Gantikan bertahan dalam peningkatan kerana ia hidup dalam konfigurasi tapak. Semak semula maknanya jika keluaran mengubah token asal atau konteksnya.

## Kekalkan penanda penggantian

Rentetan bahasa boleh mengandungi `printf` penanda seperti `%s`, `%d` atau bentuk kedudukan seperti `%1$d`. Kekalkan setiap penanda dan jenisnya. Terjemahan boleh menyusun semula hujah hanya dengan bentuk kedudukan.

Juga simpan serpihan HTML yang disengajakan, semantik tanda baca dan ruang sekeliling. Uji rentetan dengan kiraan sifar, satu dan banyak jika berkenaan.

Gunakan MessageFormatter dengan `other` untuk bentuk jamak. Tanpa `intl`, hanya `one` bagi 1 dan `other` tersedia.

Mesej tentang had tempahan, bilangan pendaftar dan penetapan semula kata laluan kini menggunakan MessageFormatter. Corak `sprintf` lama dalam `$vocab_override` masih berfungsi tetapi mencetuskan amaran sintaks lapuk apabila menerima nilai bernama.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Mesej import tentang kawasan baharu, bilik baharu dan bilangan acara kini menggunakan MessageFormatter. Sintaks apostrof ICU juga berfungsi tanpa `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Pilih bahasa antara muka

Secara lalai, MRBS memilih bahasa daripada penyemak imbas:

```php
$disable_automatic_language_changing = false;
```

Untuk memaksa satu bahasa:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Token mesti sepadan dengan fail `web/lang/lang.*` yang tersedia. Pemilihan tempat untuk tarikh dan masa boleh ditindih secara berasingan:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` juga mesti disokong oleh sistem pengendalian pelayan. `$cli_language` mengawal arahan yang dijalankan di luar pelayar. Untuk diagnosis, `$language_debug = true` menulis maklumat bahasa dan tempat ke log ralat; nyahdayakannya semula selepas menyelesaikan masalah.

## Tambah atau kekalkan bahasa aplikasi

Fail bahasa Inggeris adalah rujukan dan sandaran. Untuk mencipta bahasa yang tokennya dikesan ialah `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Kemudian:

1. Simpan PHP baris pembukaan dan setiap kekunci `$vocab`.
2. Terjemahkan nilai rentetan, bukan nama token.
3. Simpan fail sebagai UTF-8.
4. Jangan gunakan entiti HTML kecuali `&nbsp;`; tulis aksara UTF-8 secara langsung.
5. Kekalkan penanda penggantian dan penanda yang disengajakan.
6. Sahkan sintaks PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Semak kesempurnaan

Alih keluar semua salinan lama `checklang.php` daripada direktori web.

Jalankan `check_language.php` pada salinan ujian. Hanya pentadbir yang disenaraikan dalam `$auth['check_language_users']` dibenarkan mengaksesnya.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Pilih bahasa dan simulasikan kemas kini fail. Semak kekunci pendua sebelum menyimpan perubahan. Kemas kini menyimpan fail asal sebagai `lang.xx.old`.

## Terjemah halaman Bantuan dalam aplikasi

Teks bantuan tidak datang dari `$vocab`. Ia disimpan secara berasingan:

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

Nilai lama seperti `'_de'` diterima untuk keserasian tetapi tidak digunakan lagi. Tetapan adalah bebas daripada bahasa penyemak imbas, jadi uji bahawa FAQ yang dipilih sepadan dengan khalayak yang dimaksudkan. Suntingan setempat pada fail Soalan Lazim yang dihantar mesti direkodkan dan digunakan semula atau digabungkan semasa naik taraf.

## Terjemah manual ini

Tapak web dokumentasi menggunakan fail akhiran:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Bahasa Inggeris adalah sandaran dokumentasi. Fail ini tidak menjejaskan UI aplikasi MRBS atau halaman Bantuannya.

## Aliran kerja selamat naik taraf

1. Letakkan perkataan tapak sahaja dalam `$vocab_override`.
2. Simpan senarai bahasa yang diselenggara secara tempatan dan fail FAQ.
3. Bandingkan `lang.en` baharu dengan versi sebelumnya untuk token yang ditambah atau ditukar.
4. Jalankan `php -l` pada setiap fail bahasa yang ditukar.
5. Jalankan `check_language.php` pada contoh pembangunan terhad.
6. Semak perubahan FAQ secara berasingan.
7. Uji semua bahasa aktif sebelum penggunaan.

## Senarai semak pengesahan

- Pengesanan penyemak imbas dan lalai terpaksa memilih bahasa yang diharapkan.
- Token yang hilang kembali kepada bahasa Inggeris yang boleh difahami.
- Halaman navigasi, borang, ralat, kelulusan dan pentadbiran dipaparkan dengan betul.
- `%s`, `%d`, dan penanda kedudukan menerima nilai yang betul.
- Tarikh, masa, hari bekerja dan zon waktu menggunakan tempat yang dimaksudkan.
- Subjek dan badan e-mel, laporan, eksport dan kerja baris arahan menggunakan bahasa yang dimaksudkan.
- Medan tersuai, jenis tempahan, ruang letak dan mesej pengesahan diterjemahkan.
- Halaman Bantuan menggunakan fail `site_faq` yang dijangkakan.
- Log tidak mengandungi penyahpepijatan bahasa yang berterusan atau nilai bentuk sensitif.
