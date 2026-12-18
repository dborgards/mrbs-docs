# Pertanyaan yang sering diajukan

FAQ ini merangkum pertanyaan yang berulang dalam isu dukungan MRBS, baik yang masih terbuka maupun yang sudah ditutup. Jawabannya telah diperiksa terhadap MRBS 1.13.3; solusi lama tidak disertakan hanya karena pernah disebutkan dalam sebuah isu.

## Bagaimana FAQ ini dipilih

Tinjauan tersebut mencakup masalah yang memiliki setidaknya satu dari label berikut: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, dan `custom view help`.

Pada 26 Juli 2026, label `support request` saja mencakup 3.076 isu: 1.590 terbuka dan 1.486 tertutup. Banyak di antaranya merupakan kasus historis yang diimpor, penyesuaian sekali pakai, permintaan fitur, atau pertanyaan tanpa jawaban terkonfirmasi. Di bawah ini hanya disertakan pertanyaan berulang yang jawabannya masih berguna untuk versi 1.13.3. Tautan isu menunjukkan asal informasi, bukan menggantikan referensi konfigurasi terkini.

## Instalasi dan diagnosis

### Mengapa saya melihat halaman kosong atau HTTP 500?

Baca log kesalahan server web dan PHP terlebih dahulu. Halaman kosong hanyalah gejala yang terlihat; pesan kesalahan yang berguna biasanya tercatat di log. Kemudian periksa:

1. versi PHP yang didukung dan ekstensi yang diperlukan;
2. `config.inc.php` dengan `php -l config.inc.php`;
3. konektivitas basis data dan driver PDO yang cocok;
4. izin file dan konfigurasi PHP aktif; dan
5. apakah permintaan yang gagal mencapai instalasi MRBS yang diinginkan.

Jangan aktifkan tampilan kesalahan PHP publik pada sistem produksi dan jangan tempelkan kredensial ke dalam masalah. Lihat [Pemecahan masalah](../operations/troubleshooting.md). [kasus dukungan #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) asli tidak memiliki perbaikan spesifik produk yang dikonfirmasi, itulah sebabnya jawaban ini dimulai dengan bukti dari log lokal.

### Mengapa login database gagal di cPanel atau shared hosting?

Gunakan database dan nama pengguna persis yang dibuat oleh panel kontrol hosting. cPanel sering kali mengawali keduanya dengan nama akun hosting. Verifikasi juga bahwa pengguna memiliki hak istimewa pada database tersebut. `SQLSTATE[28000]` atau “Akses ditolak untuk pengguna” adalah kesalahan autentikasi atau pemberian database, bukan kesalahan tabel MRBS.

Jaga agar `$db_database`, `$db_login`, dan `$db_password` konsisten dengan nilai panel kontrol. Buat skema hanya setelah koneksi berhasil. Lihat [isu #3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) dan [Instalasi](../getting-started/installation.md).

### Mengapa perubahan konfigurasi tidak berpengaruh?

Periksa apakah Anda mengedit `config.inc.php` yang dimuat oleh penerapan dan situs ini. Nilai yang ditetapkan kemudian akan menggantikan nilai sebelumnya. Pengaturan disimpan untuk area yang ada di database; mengubah `areadefaults.inc.php` mengubah default untuk area baru saja. Dalam mode multisitus, konfirmasikan situs yang dipilih dan konfigurasinya. Terakhir, hapus atau mulai ulang PHP opcode caching jika memungkinkan.

Lihat [config.inc.php secara mendalam](../admin-guide/config-file.md) dan [Pemecahan masalah](../operations/troubleshooting.md).

## Masuk dan LDAP

### Bagaimana cara mengharuskan pengguna masuk sebelum mereka melihat kalender?

Tetapkan:

```php
$auth['deny_public_access'] = true;
```

Uji tampilan saat tidak masuk di jendela browser privat. Pengaturan ini memblokir akses publik ke kalender; pengaturan ini tidak memilih atau mengonfigurasi metode autentikasi. Lihat [isu #3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) dan [Pengguna dan izin](../admin-guide/users-and-permissions.md).

### Mengapa MRBS mengatakan bahwa ekstensi PHP LDAP tidak ada?

Pasang atau aktifkan ekstensi LDAP pada lingkungan PHP yang digunakan server web, lalu mulai ulang lingkungan tersebut. PHP pada baris perintah dan PHP pada server web dapat memuat file `php.ini` yang berbeda, jadi periksa lingkungan web dan jangan hanya mengandalkan `php -m`. Nama paket dan perintah mulai ulang bergantung pada sistem operasi dan instalasi PHP.

Lihat [isu #1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) dan [Autentikasi LDAP](../authentication/ldap.md).

### Bagaimana cara menemukan DN dasar LDAP dan DN pengguna yang benar?

Jangan menyimpulkan pohon direktori dari nama organisasi. Kueri dengan klien LDAP seperti `ldapsearch`, menggunakan server yang sama, mode TLS, DN dasar, identitas pencarian, dan atribut nama pengguna yang akan digunakan MRBS. Direktori Aktif biasanya menggunakan `sAMAccountName`; OpenLDAP biasanya menggunakan `uid`, tetapi skema direktori bersifat otoritatif.

Uji identitas pencarian secara terpisah dari pengikatan pengguna akhir dan jangan pernah mempublikasikan kata sandi pengikatan. DN yang salah adalah penyebab utama [isu #1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083).

### Bagaimana akses LDAP dibatasi pada grup?

Gunakan `$ldap_filter` untuk memutuskan direktori mana yang dapat diakses pengguna MRBS. Untuk tata letak Direktori Aktif yang keanggotaannya disimpan pada objek pengguna, filter dapat cocok dengan `memberof`. Untuk tata letak gaya OpenLDAP yang keanggotaannya disimpan pada objek grup, konfigurasikan `$ldap_filter_base_dn`, `$ldap_filter_user_attr`, dan `$ldap_filter` yang sesuai.

Gunakan nama DN dan atribut yang tepat dari direktori, uji akun yang diizinkan dan ditolak, dan konfirmasikan perilaku grup bertingkat. Filter akses ini terpisah dari `$ldap_admin_group_dn`, yang mengidentifikasi MRBS administrator. Lihat [isu #2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) dan [LDAP autentikasi](../authentication/ldap.md).

### LDAP login berfungsi; mengapa pengguna bukan administrator MRBS?

Jika `$ldap_admin_group_dn` disetel, MRBS menggunakan grup tersebut, bukan `$auth['admin']`. Konfirmasikan:

- kelompok DN lengkap;
- `$ldap_group_member_attrib` — `memberof` secara default;
- bahwa identitas pencarian LDAP dapat membaca atribut keanggotaan pengguna; dan
- apakah direktori mengembalikan keanggotaan langsung atau bersarang.

Aktifkan sementara diagnostik LDAP hanya di lingkungan pengujian yang dilindungi dan hapus diagnostik tersebut setelahnya. Di [isu #3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943), identitas pencarian awalnya tidak dapat membaca informasi grup yang diperlukan.

### Mengapa LDAP bisa gagal setelah peningkatan MRBS meskipun pengikatan kata sandi berfungsi?

MRBS saat ini mungkin perlu mencari DN dan atribut pengguna seperti nama tampilan atau email. Jika pencarian anonim tidak tersedia, konfigurasikan:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Berikan identitas pencarian hanya izin baca yang diperlukan. Simpan kata sandinya di luar akar dokumen dan sertakan dari file konfigurasi yang dilindungi. Lihat [isu #3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### Bisakah MRBS mencari lebih dari satu direktori LDAP?

Ya. Banyak pengaturan LDAP, termasuk `$ldap_host`, `$ldap_port`, `$ldap_base_dn`, dan atribut pencarian, dapat berupa array. Jika satu parameter LDAP berkemampuan array adalah sebuah array, setiap parameter berkemampuan array harus memiliki jumlah elemen yang sama, satu per direktori.

Uji login, pencarian atribut, filter akses, dan pemetaan administrator untuk setiap direktori. Lihat [isu #3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) dan bagian LDAP di `systemdefaults.inc.php`.

## Pemesanan, ruangan, dan izin

### Mengapa bidang pemesanan khusus berfungsi untuk satu pemesanan tetapi gagal untuk serangkaian pemesanan?

Setiap kolom pemesanan khusus harus ada di tabel `entry` dan `repeat` dengan nama, jenis, panjang, nullability, dan default yang sama. Perlakukan kedua kolom sebagai satu perubahan skema.

Lihat [isu #3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) dan [Bidang khusus](../admin-guide/custom-fields.md).

### Apakah kapasitas ruangan mencegah pemesanan dengan peserta terlalu banyak?

Tidak. Nilai ruangan `capacity` adalah metadata ruangan yang ditampilkan oleh MRBS; ini tidak secara otomatis dibandingkan dengan jumlah peserta pemesanan. Jika situs harus menerapkan aturan ini, tambahkan bidang khusus jumlah peserta yang identik ke `entry` dan `repeat`, lalu terapkan dan pertahankan validasi sisi server. Validasi sisi klien saja tidak cukup.

Jika pendaftaran diaktifkan, kapasitas acaranya mengontrol pendaftaran untuk acara tersebut; itu tidak secara otomatis memilih ruangan dengan ukuran yang sesuai. Lihat [isu #1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Area dan ruangan](../admin-guide/areas-and-rooms.md), dan [Bidang khusus](../admin-guide/custom-fields.md).

### Bisakah satu area menggunakan slot 30 menit di pagi hari dan slot 15 menit di kemudian hari?

Tidak melalui konfigurasi area standar. Suatu area mempunyai resolusi satu kali. Gunakan resolusi terkecil yang diperlukan sepanjang hari, atau buat area terpisah jika sumber daya dan model operasi mengizinkannya. Resolusi yang bergantung pada waktu memerlukan penyesuaian kode yang dipertahankan.

Lihat [isu #4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Mengapa pembuat pemesanan tidak dapat melihat Edit atau Hapus?

Periksa kebijakan pemesanan area yang ada melalui **Ruangan**. Batasan dan aturan pengeditan di muka/di masa mendatang untuk pemesanan sebelumnya dapat menghapus tindakan tersebut bahkan dari pembuatnya. Konfirmasikan juga identitas masuk, kepemilikan, status administrator, dan apakah item tersebut merupakan satu kejadian atau serangkaian.

Mengubah `areadefaults.inc.php` tidak memperbarui area yang ada. Lihat [isu #3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) dan [Kebijakan pemesanan](../admin-guide/booking-policies.md).

### Apakah ruangan yang dipilih dalam pemesanan multikamar terhubung secara permanen?

Nomor MRBS membuat entri pemesanan terpisah. Jika salah satu kemudian diedit atau dihapus, grup lainnya bukan grup tertaut yang tahan lama. Jangan menyalin daftar semua ruangan yang dipilih ke dalam setiap deskripsi kecuali situs juga menyimpan daftar tersebut selama operasi pembuatan, pengeditan, dan penghapusan.

Lihat [isu #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Dapatkah saya menambahkan lebih banyak tingkat akses atau memberikan akses laporan khusus peran saja?

Standar MRBS menggunakan tingkat akses 0, 1, dan 2. Peran numerik tambahan dan izin khusus halaman memerlukan penyesuaian, pengujian, dan peninjauan otorisasi lokal setelah setiap peningkatan. Patch dari masalah lama bukanlah opsi konfigurasi yang didukung.

Lebih memilih delegasi area/ruangan standar dan laporan publik dengan daftar izin sempit jika memenuhi persyaratan. Lihat [isu #3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) dan [Pengguna dan izin](../admin-guide/users-and-permissions.md).

## Email, bahasa, dan waktu

### Mengapa proses debug email melaporkan “Tidak ada penerima”?

Aktifkan setidaknya satu peran penerima yang dituju:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Untuk opsi pertama, atur `$mail_settings['recipients']`. Untuk administrator area dan ruangan, simpan alamat email mereka di MRBS. LDAP pengguna memerlukan atribut email yang dapat dibaca dan dipetakan dengan benar saat pemesan diberi tahu. Kemudian uji buat, edit, dan hapus acara secara terpisah.

Lihat [isu #3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) dan [Pemberitahuan email](../admin-guide/email.md).

### Bisakah MRBS mengirim email kepada pemesan lima menit sebelum waktu pemesanan dimulai?

Tidak. MRBS 1.13.3 dapat [mengirim pemberitahuan email](../admin-guide/email.md) saat pemesanan dibuat, diubah, atau dihapus. Pengaturan `$mail_settings['booker']` menentukan apakah pemesan menerima pemberitahuan, tetapi tidak menjadwalkan pengingat sebelum waktu mulai. `$reminders_enabled` dan `$reminder_interval` menentukan apakah dan seberapa sering pengguna dapat mengingatkan administrator tentang pemesanan yang menunggu persetujuan.

Untuk pemesanan berdasarkan jam, jalankan tugas cron khusus setiap menit untuk memeriksa pemesanan yang akan segera dimulai. Proses setiap pemesanan dalam satu rangkaian secara terpisah. Setelah layanan email menerima pesan, simpan ID entri dan waktu mulai secara terpisah dari kolom `reminded` yang digunakan MRBS untuk persetujuan.

Agar ruangan yang tidak terpakai bisa dipesan kembali, sertakan tautan ke pemesanan yang bersangkutan dan berikan waktu yang cukup untuk membatalkannya sesuai [kebijakan pemesanan area](../admin-guide/booking-policies.md).

Lihat [isu #4101](https://github.com/meeting-room-booking-system/mrbs-code/issues/4101) dan [isu #2463](https://github.com/meeting-room-booking-system/mrbs-code/issues/2463). Untuk mencari alamat email melalui LDAP, lihat [isu #3434](https://github.com/meeting-room-booking-system/mrbs-code/issues/3434).

### Nilai mana yang harus saya gunakan untuk `$override_locale`?

Gunakan tag bahasa BCP 47 seperti `en`, `en-GB`, `de`, `fr`, atau `es`, bukan string lokal sistem operasi. Server harus tetap memiliki data lokal yang sesuai. Pada sistem mirip Unix, `locale -a` menampilkan lokal yang diinstal.

Biarkan `$override_locale` kosong untuk menggunakan MRBS pemilihan otomatis. Lihat [isu #3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) dan [Teks dan terjemahan](../admin-guide/text-and-translations.md).

### Mengapa waktu yang ditampilkan tepat satu jam salah?

Periksa, secara berurutan:

1. zona waktu ruangan dan area;
2. global `$timezone`;
3. paket data zona waktu dan zona waktu PHP;
4. transisi musim panas pada tanggal yang terkena dampak; dan
5. apakah stempel waktu yang disimpan atau hanya tampilannya saja yang salah.

Gunakan zona waktu IANA seperti `Europe/Berlin`. Pengaturan `$force_strftime` hanya mengubah format tanggal.

[Pemecahan masalah](../operations/troubleshooting.md) · [`web/systemdefaults.inc.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/web/systemdefaults.inc.php)

### Bagaimana cara menyesuaikan atau menerjemahkan halaman Bantuan dan teks antarmuka?

Halaman Bantuan dalam aplikasi dimuat dari `web/site_faq/`. Misalnya, bahasa Spanyol menggunakan `site_faq_es.html`; atur `$faqfilelang = 'es'` ketika bahasa harus dipilih secara eksplisit. Simpan file terjemahan lengkap untuk setiap bahasa yang didukung.

Untuk perubahan antarmuka singkat, gunakan `$vocab_override[LANG][TOKEN]` di `config.inc.php` daripada mengedit `web/lang/lang.*`. Bidang database khusus menggunakan token seperti `entry.catering`.

Lihat [isu #2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) dan [Teks dan terjemahan](../admin-guide/text-and-translations.md).

## Laporan, multisitus, dan penyesuaian

### Bagaimana cara pekerjaan terjadwal mengekspor laporan atau data iCalendar?

Laporan GET yang tidak diautentikasi dinonaktifkan secara default. Jika informasi mungkin terekspos dengan cara ini, aktifkan dengan sengaja dan batasi dengan:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Gunakan kunci yang tidak dapat ditebak, daftar izin area/ruangan sempit, HTTPS, dan penjadwal yang dilindungi. Uji keluaran persisnya saat keluar. URL laporan secara efektif merupakan kredensial dan dapat bocor melalui log atau riwayat.

Lihat [isu #3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) dan [Cari dan laporkan](../user-guide/search-and-reports.md).

### Bisakah beberapa situs MRBS berbagi satu set tabel?

Tidak, tidak jika pemesanan dan pengaturannya harus terpisah. Setiap situs memerlukan tabel MRBS tersendiri, baik di database terpisah atau dengan `$db_tbl_prefix` unik di database bersama. Kode dapat dibagikan, namun kumpulan tabel tidak boleh tumpang tindih.

Buat tabel setiap situs dengan skrip skema MRBS dan terapkan awalannya secara konsisten. Lihat [isu #3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) dan [Multisitus](../operations/multisite.md).

### Apakah setiap tampilan atau tema yang diminta tersedia melalui konfigurasi?

Tidak. Permintaan seperti memasukkan teks ruangan tambahan ke dalam tata letak kalender tertentu, menghubungkan pemesanan independen, menambahkan tingkat akses, atau mengganti arsitektur tema mungkin memerlukan perubahan kode. Sebelum menerapkan patch dari masalah dukungan:

- periksa apakah 1.13.3 sudah memiliki titik pengaturan atau ekstensi;
- menyimpan perubahan di luar file yang dihasilkan dan vendor;
- menambahkan tes untuk membuat, mengedit, menghapus, privasi, dan izin; dan
- catat penyesuaian untuk peningkatan berikutnya.

Contohnya termasuk [edisi tampilan khusus #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) dan [permintaan tema #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).
