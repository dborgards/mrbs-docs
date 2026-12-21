# Pencarian dan laporan

Pencarian membantu pengguna menemukan pemesanan. Laporan memberikan hasil terstruktur untuk rentang tanggal dan dapat diekspor.

## Cari

Gunakan pencarian ketika Anda mengetahui bagian dari judul pemesanan, deskripsi, pembuat, atau bidang terindeks lainnya. Hasil diberi nomor halaman; ukuran halaman default dikontrol oleh `$search["count"]`.

Bidang pribadi dan detail pemesanan tetap tunduk pada kontrol akses.

## Laporan

Laporan dapat disaring berdasarkan:

- rentang tanggal;
- area atau ruangan;
- jenis pemesanan;
- pencipta;
- deskripsi atau kolom pemesanan lainnya; dan
- bidang khusus ditambahkan ke database.

Periode laporan default adalah 60 hari di MRBS 1.14.0.

## Ekspor

Bergantung pada laporan dan konfigurasi instalasi, hasilnya dapat diunduh sebagai CSV, spreadsheet, atau format lain yang didukung.

Entri kalender juga dapat diekspor sebagai data iCalendar. Hal ini dimaksudkan untuk pertukaran dengan klien kalender dan sistem penjadwalan lainnya.

Ekspor CSV menambahkan apostrof sebelum teks yang diawali `=`, `+`, `-`, `@`, `TAB`, `CR`. Angka tidak berubah.

```text
@team  →  '@team
-12    →  -12
```

## Laporan publik

Administrator dapat mengekspos laporan yang dipilih tanpa autentikasi normal menggunakan kunci laporan dan daftar yang diizinkan. Ini dinonaktifkan secara default.

!!! warning

    Akses laporan publik dapat mengungkapkan informasi pemesanan. Batasi area dan ruangan yang diizinkan, gunakan kunci yang tidak dapat ditebak, dan verifikasi hasilnya saat keluar sebelum memublikasikan tautan.
