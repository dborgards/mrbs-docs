# Bidang khusus

MRBS 1.12.2 dapat mengenali kolom basis data tambahan dan menggunakannya sebagai bidang untuk pemesanan, ruangan, dan pengguna. Karena itu, bidang khusus merupakan perluasan skema, bukan pengaturan yang membuat kolom secara otomatis.

!!! warning "Cadangkan dulu"

    Cadangkan database dan uji perubahan pada instans non-produksi. MRBS peningkatan tidak membuat, memigrasikan, atau menghapus kolom spesifik situs.

## Tempat bidang khusus didukung

| Tabel basis data | Tujuan | Aturan penting |
| --- | --- | --- |
| `entry` | Data tambahan untuk pemesanan individu | Tambahkan kolom yang sama ke `repeat` |
| `repeat` | Data templat untuk pemesanan berulang | Pertahankan nama, jenis, panjang, nullability, dan default tetap identik dengan `entry` |
| `room` | Ruang ekstra atau properti sumber daya | Ditampilkan dan diedit dengan data ruangan |
| `users` | Data profil pengguna tambahan | Hanya digunakan dengan autentikasi basis data |

Kolom `entry` tanpa kolom `repeat` yang identik menyebabkan operasi pemesanan berulang gagal. Perlakukan pasangan ini sebagai satu perubahan skema.

Gunakan hanya huruf, angka, dan garis bawah pada nama kolom. Untuk kompatibilitas dengan PostgreSQL, awali dengan huruf atau garis bawah. Lebih suka nama yang stabil dengan huruf kecil seperti `participant_count` atau `catering`.

## Jenis basis data yang didukung

| Tipe SQL | MRBS kendali |
| --- | --- |
| `TEXT` | Teks multi-baris |
| `VARCHAR` | Input teks atau teks multi-baris, bergantung pada panjang maksimumnya |
| `DATE` | Masukan tanggal |
| `DECIMAL` / `NUMERIC` | Masukan angka |
| `INT` | Masukan bilangan bulat |
| `SMALLINT` / `TINYINT` | Kotak centang, diartikan sebagai nilai Boolean |

Gunakan `SMALLINT` untuk bidang khusus Boolean di PostgreSQL dan `TINYINT` di MySQL. Tipe kolom lainnya tidak didukung oleh penanganan bidang kustom otomatis.

## Tambahkan bidang ke skema

Contoh-contoh ini mengasumsikan awalan tabel default `mrbs_`. Gantilah jika `$db_tbl_prefix` memiliki nilai lain.

### Bidang pemesanan

Contoh ini menambahkan pilihan katering opsional:

```sql
ALTER TABLE mrbs_entry
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;

ALTER TABLE mrbs_repeat
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;
```

Kedua pernyataan tersebut dapat digunakan dengan MySQL dan PostgreSQL. Verifikasi definisi yang dihasilkan di kedua tabel sebelum membuka formulir pemesanan.

### Kotak centang ruangan

=== "MySQL"

    ```sql
    ALTER TABLE mrbs_room
      ADD COLUMN coffee_machine TINYINT NOT NULL DEFAULT 0;
    ```

=== "PostgreSQL"

    ```sql
    ALTER TABLE mrbs_room
      ADD COLUMN coffee_machine SMALLINT NOT NULL DEFAULT 0;
    ```

Di MRBS 1.12.2, default database digunakan saat baris baru dibuat. Pilih default dengan sengaja, terutama untuk bidang wajib dan kotak centang.

## Berikan label terjemahan pada bidang tersebut

Tanpa override, MRBS mendapatkan label dari nama kolom. Tentukan satu label per bahasa aktif di `config.inc.php`:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';
```

Untuk pasangan `entry`/`repeat`, tentukan saja `entry.catering`; tidak diperlukan token `repeat.catering`. Bidang ruangan dan pengguna menggunakan token seperti `room.coffee_machine` dan `users.phone`.

Lihat [Teks dan terjemahan](text-and-translations.md) untuk penggantian kosakata, file bahasa, dan halaman Bantuan yang diterjemahkan.

## Pilih perilaku masukan

### Pilihan tetap

`$select_options` menggantikan masukan gratis dengan daftar pilihan:

```php
$select_options['entry.catering'] = array(
    ''  => 'Please select',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);
```

Untuk array asosiatif, MRBS menyimpan kunci (`c`) dan menampilkan, mencari, dan melaporkan nilainya (`Coffee`). Hal ini memungkinkan perubahan kata-kata tanpa menulis ulang data yang disimpan.

Hindari kunci yang hanya terdiri dari angka: PHP mengonversi kunci string seperti bilangan bulat menjadi bilangan bulat, sehingga MRBS dapat menafsirkan larik sebagai terindeks. Sertakan pilihan kosong ketika pilihan wajib harus dimulai tanpa dipilih.

`$select_options` didukung untuk bidang `entry.name`, `entry.description`, bidang khusus `entry`, dan bidang khusus `users`. Keterangan opsi yang dikonfigurasi adalah string seluruh situs; label bidangnya sendiri dapat diterjemahkan dengan `$vocab_override`.

### Saran dengan masukan gratis

Gunakan `$datalist_options` untuk saran sambil tetap menerima nilai lain:

```php
$datalist_options['entry.catering'] = array(
    'Coffee',
    'Sandwiches',
    'Hot lunch',
);
```

Ini mendukung bidang yang sama dengan `$select_options`. Dengan daftar data asosiatif, kunci yang disimpan dapat mengejutkan pengguna, jadi ujilah perilakunya sebelum digunakan.

## Bidang wajib, pribadi, dan tervalidasi

Jadikan bidang wajib di mana saja:

```php
$is_mandatory_field['entry.catering'] = true;
```

Atau hanya di area dengan ID database 1 dan 3:

```php
$is_mandatory_field['entry.catering'] = array(1, 3);
```

Aturan wajib khusus area hanya berlaku untuk bidang `entry`. Kotak centang wajib harus dicentang sebelum diserahkan.

Bidang khusus pribadi didukung untuk `entry` dan `users`:

```php
$is_private_field['entry.internal_notes'] = true;
$is_private_field['users.phone'] = true;
```

Ini melindungi nilai hanya ketika pemesanan pribadi diaktifkan dan dikonfigurasi. Uji setiap peran yang relevan; jangan gunakan privasi UI sebagai pengganti meminimalkan data sensitif.

Validasi pola saat ini terbatas pada kolom teks khusus `users`:

```php
$pattern['users.zip_code'] = '^[0-9]{5}(?:-[0-9]{4})?$';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a ZIP code such as 12345 or 12345-6789';
```

Bidang teks entri dapat memiliki placeholder yang diterjemahkan:

```php
$vocab_override['en']['entry.catering.placeholder'] =
    'State allergies or special requirements';
```

Pola sisi klien meningkatkan umpan balik namun tidak mengubah bidang menjadi tempat yang aman untuk rahasia atau markup yang tidak tepercaya.

## Atur urutan bidang

Tempatkan bidang pemesanan secara eksplisit di halaman buat dan lihat:

```php
$edit_entry_field_order = array(
    'name',
    'catering',
    'description',
);
```

Bidang yang tidak terdaftar akan ditambahkan dalam urutan normalnya. Bidang khusus juga dapat ditempatkan di formulir pencarian laporan:

```php
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
    'roommatch',
);
```

## Contoh lengkap

Setelah menambahkan `catering` ke kedua tabel pemesanan:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';

$select_options['entry.catering'] = array(
    ''  => '—',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);

$is_mandatory_field['entry.catering'] = array(1, 3);
$edit_entry_field_order = array('name', 'catering', 'description');
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
);
```

Keterangan opsi dalam contoh ini tetap sama di setiap bahasa UI. Jika teks opsi terjemahan merupakan persyaratan, rancang dan uji ekstensi khusus situs daripada berasumsi `$select_options` menerjemahkannya secara otomatis.

## Ubah, hapus, dan tingkatkan

Sebelum memperpendek kolom atau mengubah tipenya, periksa nilai yang ada dan uji konversinya. Sebelum menghapus suatu bidang, hapus referensi konfigurasinya, terapkan perubahan tersebut, konfirmasikan aplikasi berfungsi, dan baru kemudian hapus kolom tersebut melalui proses perubahan database normal. Untuk kolom pemesanan, ubah `entry` dan `repeat`.

Catat setiap kolom khusus dalam dokumentasi operasi situs dan periksa kembali setelah setiap peningkatan MRBS. Skrip skema standar MRBS tidak memiliki kolom ini.

## Daftar periksa verifikasi

- Definisi `entry` dan `repeat` identik untuk setiap bidang pemesanan.
- Membuat, mengedit, melihat, menyalin, dan menghapus pemesanan berfungsi.
- Rangkaian berulang dan satu kejadian dapat diedit dengan benar.
- Default basis data diterapkan pada rekaman baru.
- Perilaku wajib, pribadi, pilih, daftar data, dan validasi bekerja berdasarkan peran dan area.
- Label muncul di setiap bahasa yang dikonfigurasi.
- Pencarian, laporan, email, ekspor kalender, dan impor/ekspor menunjukkan nilai aman.
- Ruang dan administrasi pengguna hanya menampilkan bidang yang diinginkan.
- Prosedur pencadangan dan pemulihan mencakup skema yang diperluas.
