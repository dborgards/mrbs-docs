# Soalan lazim

Soalan Lazim ini memendekkan soalan berulang daripada isu sokongan MRBS terbuka dan tertutup. Jawapan telah disemak dengan MRBS 1.12.2; penyelesaian lama tidak disertakan hanya kerana ia pernah muncul dalam isu.

## Cara Soalan Lazim ini dipilih

Semakan meliputi isu yang mengandungi sekurang-kurangnya satu daripada label ini: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, dan `custom view help`.

Pada 26 Julai 2026, label `support request` sahaja mengandungi 3,076 keluaran: 1,590 terbuka dan 1,486 ditutup. Kebanyakan adalah kes sejarah yang diimport, penyesuaian sekali sahaja, permintaan ciri atau soalan tanpa jawapan yang disahkan. Hanya soalan berulang dengan jawapan yang masih berguna untuk 1.12.2 disertakan di bawah. Pautan isu memberikan asal, bukan pengganti untuk rujukan konfigurasi semasa.

## Pemasangan dan diagnosis

### Mengapa saya melihat halaman kosong atau HTTP 500?

Baca log ralat pelayan web dan PHP dahulu. Halaman kosong hanyalah simptom yang boleh dilihat; ralat berguna biasanya dalam log. Kemudian semak:

1. versi PHP yang disokong dan sambungan yang diperlukan;
2. `config.inc.php` dengan `php -l config.inc.php`;
3. sambungan pangkalan data dan pemacu PDO padanan;
4. kebenaran fail dan konfigurasi PHP aktif; dan
5. sama ada permintaan yang gagal mencapai pemasangan MRBS yang dimaksudkan.

Jangan dayakan paparan ralat PHP awam pada sistem pengeluaran dan jangan tampalkan bukti kelayakan ke dalam isu. Lihat [Menyelesaikan masalah](../operations/troubleshooting.md). [kes sokongan #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) asal tidak mempunyai pembetulan khusus produk yang disahkan, itulah sebabnya jawapan ini bermula dengan bukti daripada log tempatan.

### Mengapakah log masuk pangkalan data gagal pada cPanel atau hosting kongsi?

Gunakan pangkalan data dan nama pengguna yang tepat yang dibuat oleh panel kawalan pengehosan. cPanel sering memberi awalan kedua-duanya dengan nama akaun pengehosan. Juga sahkan bahawa pengguna mempunyai keistimewaan pada pangkalan data tersebut. `SQLSTATE[28000]` atau “Akses ditolak untuk pengguna” ialah pengesahan pangkalan data atau ralat pemberian, bukan ralat jadual MRBS.

Pastikan `$db_database`, `$db_login` dan `$db_password` konsisten dengan nilai panel kawalan. Cipta skema hanya selepas sambungan berjaya. Lihat [isu #3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) dan [Pemasangan](../getting-started/installation.md).

### Mengapa perubahan konfigurasi tidak mempunyai kesan?

Semak sama ada anda telah mengedit `config.inc.php` yang dimuatkan oleh penggunaan dan tapak ini. Nilai yang diberikan kemudian menggantikan nilai yang lebih awal. Tetapan disimpan untuk kawasan sedia ada secara langsung dalam pangkalan data; menukar `areadefaults.inc.php` menukar lalai untuk kawasan baharu sahaja. Dalam mod berbilang tapak, sahkan tapak yang dipilih dan konfigurasinya. Akhir sekali, kosongkan atau mulakan semula PHP caching opcode jika berkenaan.

Lihat [config.inc.php secara mendalam](../admin-guide/config-file.md) dan [Menyelesaikan masalah](../operations/troubleshooting.md).

## Log masuk dan LDAP

### Bagaimanakah saya boleh meminta pengguna melog masuk sebelum mereka melihat kalendar?

Set:

```php
$auth['deny_public_access'] = true;
```

Uji paparan yang dilog keluar dalam tetingkap penyemak imbas peribadi. Tetapan ini menyekat akses kalendar awam; ia tidak memilih atau mengkonfigurasi bahagian belakang pengesahan. Lihat [isu #3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) dan [Pengguna dan kebenaran](../admin-guide/users-and-permissions.md).

### Mengapakah MRBS mengatakan bahawa sambungan PHP LDAP tiada?

Pasang atau dayakan sambungan LDAP untuk masa jalan PHP yang digunakan oleh pelayan web, kemudian mulakan semula masa jalan itu. Baris arahan PHP dan pelayan web PHP boleh memuatkan fail `php.ini` berbeza, jadi sahkan masa jalan web dan bukannya bergantung hanya pada `php -m`. Nama pakej yang tepat dan arahan mulakan semula bergantung pada sistem pengendalian dan pemasangan PHP.

Lihat [isu #1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) dan [LDAP pengesahan](../authentication/ldap.md).

### Bagaimanakah cara saya mencari DN asas LDAP dan DN pengguna yang betul?

Jangan simpulkan pepohon direktori daripada nama organisasi. Soalnya dengan pelanggan LDAP seperti `ldapsearch`, menggunakan pelayan yang sama, mod TLS, DN asas, identiti carian dan atribut nama pengguna yang akan digunakan MRBS. Direktori Aktif biasanya menggunakan `sAMAccountName`; OpenLDAP biasanya menggunakan `uid`, tetapi skema direktori adalah berwibawa.

Uji identiti carian secara berasingan daripada bind pengguna akhir dan jangan sekali-kali menerbitkan kata laluan bind. DN yang salah ialah punca dalam [isu #1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083).

### Bagaimanakah akses LDAP dihadkan kepada kumpulan?

Gunakan `$ldap_filter` untuk memutuskan pengguna direktori yang boleh mengakses MRBS. Untuk susun atur Active Directory yang mana keahlian disimpan pada objek pengguna, penapis boleh sepadan dengan `memberof`. Untuk reka letak gaya OpenLDAP di mana keahlian disimpan pada objek kumpulan, konfigurasikan `$ldap_filter_base_dn`, `$ldap_filter_user_attr` dan `$ldap_filter` yang sesuai.

Gunakan nama DN dan atribut yang tepat daripada direktori, uji akaun yang dibenarkan dan ditolak, dan sahkan cara kumpulan bersarang berkelakuan. Penapis akses ini berasingan daripada `$ldap_admin_group_dn`, yang mengenal pasti MRBS pentadbir. Lihat [isu #2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) dan [LDAP pengesahan](../authentication/ldap.md).

### LDAP log masuk berfungsi; kenapa pengguna bukan pentadbir MRBS?

Apabila `$ldap_admin_group_dn` ditetapkan, MRBS menggunakan kumpulan itu dan bukannya `$auth['admin']`. Sahkan:

- kumpulan penuh DN;
- `$ldap_group_member_attrib` — `memberof` secara lalai;
- bahawa identiti carian LDAP boleh membaca atribut keahlian pengguna; dan
- sama ada direktori itu mengembalikan keahlian langsung atau bersarang.

Dayakan sementara diagnostik LDAP hanya dalam persekitaran ujian yang dilindungi dan alih keluarnya selepas itu. Dalam [isu #3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943), identiti carian tidak dapat membaca maklumat kumpulan yang diperlukan pada mulanya.

### Mengapakah LDAP gagal selepas MRBS naik taraf walaupun kata laluan mengikat berfungsi?

MRBS semasa mungkin perlu mencari DN dan atribut pengguna seperti nama paparan atau e-mel. Jika carian tanpa nama tidak tersedia, konfigurasikan:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Berikan identiti carian hanya kebenaran baca yang diperlukan. Simpan kata laluannya di luar akar dokumen dan masukkannya daripada fail konfigurasi yang dilindungi. Lihat [isu #3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### Bolehkah MRBS mencari lebih daripada satu direktori LDAP?

ya. Banyak tetapan LDAP, termasuk `$ldap_host`, `$ldap_port`, `$ldap_base_dn` dan atribut carian, boleh menjadi tatasusunan. Jika satu parameter LDAP mampu tatasusunan ialah tatasusunan, setiap parameter mampu tatasusunan mesti mempunyai bilangan elemen yang sama, satu bagi setiap direktori.

Uji log masuk, carian atribut, penapis akses dan pemetaan pentadbir untuk setiap direktori. Lihat [isu #3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) dan bahagian LDAP dalam `systemdefaults.inc.php`.

## Tempahan, bilik dan kebenaran

### Mengapakah medan tempahan tersuai berfungsi untuk satu tempahan tetapi gagal untuk satu siri?

Setiap lajur tempahan tersuai mesti wujud dalam kedua-dua jadual `entry` dan `repeat` dengan nama, jenis, panjang, kebolehbatalan dan lalai yang sama. Anggap kedua-dua lajur sebagai satu perubahan skema.

Lihat [isu #3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) dan [Medan tersuai](../admin-guide/custom-fields.md).

### Adakah kapasiti bilik menghalang tempahan dengan terlalu ramai peserta?

Tidak. Nilai bilik `capacity` ialah metadata bilik yang dipaparkan oleh MRBS; ia tidak dibandingkan secara automatik dengan kiraan peserta tempahan. Jika tapak mesti menguatkuasakan peraturan ini, tambahkan medan tersuai kiraan peserta yang sama pada `entry` dan `repeat`, kemudian laksanakan dan kekalkan pengesahan bahagian pelayan. Pengesahan pihak pelanggan sahaja tidak mencukupi.

Jika pendaftaran didayakan, kapasiti acaranya mengawal pendaftaran untuk acara itu; ia tidak secara automatik memilih bilik bersaiz sesuai. Lihat [isu #1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Kawasan dan bilik](../admin-guide/areas-and-rooms.md) dan [Medan tersuai](../admin-guide/custom-fields.md).

### Bolehkah satu kawasan menggunakan slot 30 minit pada waktu pagi dan slot 15 minit kemudian?

Bukan melalui konfigurasi kawasan standard. Kawasan mempunyai resolusi satu masa. Gunakan resolusi terkecil yang diperlukan untuk sepanjang hari, atau buat kawasan berasingan apabila sumber dan model pengendalian membenarkannya. Resolusi bergantung masa memerlukan penyesuaian kod yang dikekalkan.

Lihat [isu #4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Mengapakah pencipta tempahan tidak boleh melihat Edit atau Padam?

Semak polisi tempahan kawasan sedia ada melalui **Bilik**. Had dan peraturan pengeditan awal/masa hadapan untuk tempahan yang lalu boleh mengalih keluar tindakan tersebut walaupun daripada pencipta. Sahkan juga identiti yang dilog masuk, pemilikan, status pentadbir dan sama ada item itu adalah satu kejadian atau satu siri.

Menukar `areadefaults.inc.php` tidak mengemas kini kawasan sedia ada. Lihat [isu #3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) dan [Polisi tempahan](../admin-guide/booking-policies.md).

### Adakah bilik dipilih dalam tempahan berbilang bilik dipautkan secara kekal?

Tidak. MRBS mencipta entri tempahan berasingan. Jika satu diedit atau dipadamkan kemudian, yang lain bukanlah kumpulan terpaut yang tahan lama. Jangan salin senarai yang dijana untuk semua bilik yang dipilih ke dalam setiap perihalan melainkan tapak itu juga mengekalkan senarai itu sepanjang operasi membuat, mengedit dan memadam.

Lihat [isu #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Bolehkah saya menambah lebih banyak tahap akses atau memberikan akses laporan peranan tersuai sahaja?

Standard MRBS menggunakan tahap akses 0, 1 dan 2. Peranan angka tambahan dan kebenaran khusus halaman memerlukan penyesuaian keizinan tempatan, ujian dan semakan selepas setiap peningkatan. Tampalan daripada isu lama bukan pilihan konfigurasi yang disokong.

Lebih suka delegasi kawasan/bilik standard dan laporan awam dengan senarai dibenarkan sempit yang memenuhi keperluan. Lihat [isu #3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) dan [Pengguna dan kebenaran](../admin-guide/users-and-permissions.md).

## E-mel, bahasa dan masa

### Mengapakah penyahpepijatan e-mel melaporkan "Tiada penerima"?

Dayakan sekurang-kurangnya satu peranan penerima yang dimaksudkan:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Untuk pilihan pertama, tetapkan `$mail_settings['recipients']`. Untuk pentadbir kawasan dan bilik, kekalkan alamat e-mel mereka di MRBS. LDAP pengguna memerlukan atribut e-mel yang boleh dibaca dan dipetakan dengan betul apabila penempah dimaklumkan. Kemudian uji buat, edit dan padam acara secara berasingan.

Lihat [isu #3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) dan [Pemberitahuan e-mel](../admin-guide/email.md).

### Nilai manakah yang harus saya gunakan untuk `$override_locale`?

Gunakan teg bahasa BCP 47 seperti `en`, `en-GB`, `de`, `fr` atau `es`, bukan rentetan tempat sistem pengendalian. Pelayan mesti masih mempunyai data tempat yang sesuai. Pada sistem seperti Unix, `locale -a` menunjukkan tempat yang dipasang.

Biarkan `$override_locale` kosong untuk menggunakan MRBS pemilihan automatik. Lihat [isu #3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) dan [Teks dan terjemahan](../admin-guide/text-and-translations.md).

### Mengapa masa yang dipaparkan tepat satu jam salah?

Semak, mengikut urutan:

1. zon waktu bilik dan kawasan;
2. global `$timezone`;
3. PHP zon waktu dan pakej data zon waktu;
4. peralihan penjimatan siang tarikh yang terjejas; dan
5. sama ada cap masa yang disimpan atau hanya paparannya salah.

Gunakan zon waktu IANA seperti `Europe/Berlin`, bukan ofset UTC tetap. Isu lama menyebut penyelesaian pemformatan khusus versi; `$force_strftime` bukan tetapan dalam MRBS 1.12.2 dan tidak boleh disalin daripada [isu #3967](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967). Lihat [Menyelesaikan masalah](../operations/troubleshooting.md).

### Bagaimanakah saya boleh menyesuaikan atau menterjemah halaman Bantuan dan teks antara muka?

Halaman Bantuan dalam aplikasi dimuatkan daripada `web/site_faq/`. Contohnya, bahasa Sepanyol menggunakan `site_faq_es.html`; tetapkan `$faqfilelang = 'es'` apabila bahasa mesti dipilih secara eksplisit. Simpan fail terjemahan lengkap untuk setiap bahasa yang disokong.

Untuk perubahan antara muka pendek, gunakan `$vocab_override[LANG][TOKEN]` dalam `config.inc.php` dan bukannya mengedit `web/lang/lang.*`. Medan pangkalan data tersuai menggunakan token seperti `entry.catering`.

Lihat [isu #2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) dan [Teks dan terjemahan](../admin-guide/text-and-translations.md).

## Laporan, berbilang tapak dan penyesuaian

### Bagaimanakah kerja berjadual boleh mengeksport laporan atau data iCalendar?

Laporan GET yang tidak disahkan dilumpuhkan secara lalai. Jika maklumat itu mungkin didedahkan dengan cara ini, dayakannya dengan sengaja dan hadkannya dengan:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Gunakan kunci yang tidak boleh digunakan, senarai dibenarkan kawasan/bilik sempit, HTTPS dan penjadual yang dilindungi. Uji output yang tepat semasa log keluar. URL laporan secara berkesan adalah bukti kelayakan dan boleh bocor melalui log atau sejarah.

Lihat [isu #3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) dan [Carian dan laporan](../user-guide/search-and-reports.md).

### Bolehkah berbilang tapak MRBS berkongsi satu set jadual?

Tidak, tidak jika tempahan dan tetapan mereka mesti berasingan. Setiap tapak memerlukan MRBS jadualnya sendiri, sama ada dalam pangkalan data berasingan atau dengan `$db_tbl_prefix` unik dalam pangkalan data dikongsi. Kod boleh dikongsi, tetapi set jadual tidak boleh bertindih.

Cipta setiap jadual tapak dengan skrip skema MRBS dan gunakan awalannya secara konsisten. Lihat [isu #3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) dan [Berbilang tapak](../operations/multisite.md).

### Adakah setiap paparan atau tema yang diminta tersedia melalui konfigurasi?

Tidak. Permintaan seperti memasukkan teks bilik tambahan ke dalam susun atur kalendar tertentu, memautkan tempahan bebas, menambah tahap akses atau menggantikan seni bina tema mungkin memerlukan perubahan kod. Sebelum menggunakan tampung daripada isu sokongan:

- semak sama ada 1.12.2 sudah mempunyai tetapan atau titik lanjutan;
- simpan perubahan di luar fail yang dijana dan vendor;
- tambah ujian untuk membuat, mengedit, memadam, privasi dan kebenaran; dan
- rekod penyesuaian untuk naik taraf seterusnya.

Contohnya termasuk [isu paparan tersuai #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) dan [permintaan tema #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).