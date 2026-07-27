# Persediaan pertama

Lengkapkan langkah ini sebelum membuka MRBS kepada pengguna biasa.

## Buat pentadbir pertama

Kaedah pengesahan lalai ialah `db`. Pada pemasangan baharu MRBS meminta anda membuat akaun pentadbir pertama.

Gunakan akaun unik dengan kata laluan yang kukuh. Buat akaun bukan pentadbir yang berasingan untuk tempahan biasa dan bukannya menggunakan akaun pentadbir untuk kerja harian.

Jika anda memilih bahagian belakang pengesahan yang lain, tentukan pemetaan pentadbirnya sebelum meneruskan. Lihat [Pengesahan](../authentication/index.md).

## Buat kawasan

**kawasan** mengumpulkan bilik yang berkongsi lokasi, jadual waktu atau dasar tempahan. Contohnya termasuk bangunan, pejabat, kampus atau koleksi peralatan.

1. Log masuk sebagai pentadbir.
2. Buka **Bilik**.
3. Tambah kawasan.
4. Tetapkan zon waktu, waktu buka, peleraian masa dan dasar tempahannya.
5. Simpan lokasi tersebut.

Tetapan kawasan yang disimpan dalam pangkalan data digunakan untuk kawasan itu. Perubahan kepada `areadefaults.inc.php` atau penggantian yang setara hanya mempengaruhi kawasan yang dibuat kemudian.

## Buat bilik

Setiap sumber yang boleh ditempah diwakili sebagai bilik.

1. Buka kawasan dari **Bilik**.
2. Tambah bilik.
3. Beri nama dan penerangan yang jelas.
4. Tambahkan butiran hubungan atau alamat pentadbir jika perlu.
5. Simpan bilik.

Bilik boleh mewakili lebih daripada bilik mesyuarat fizikal—contohnya kenderaan, peralatan, meja atau ruang mengajar.

## Buat tempahan ujian

Buka paparan kalendar, pilih slot masa yang tersedia dan buat tempahan ujian singkat. Sahkan bahawa:

- tempahan muncul dalam bilik dan zon waktu yang dijangkakan;
- satu lagi tempahan bertindih ditolak;
- pencipta boleh mengedit atau memadam tempahan;
- pentadbir boleh menguruskannya; dan
- penerima e-mel yang dikonfigurasikan menerima mesej.

Padamkan tempahan ujian apabila pengesahan selesai.

## Semak pemasangan

Sebagai pentadbir, buka **Help** dan sahkan:

- MRBS melaporkan versi 1.12.2;
- sistem pangkalan data yang dijangka disambungkan;
- kaedah pengesahan dan sesi yang dimaksudkan adalah aktif;
- masa pelayan dan zon waktu bilik adalah betul; dan
- diperlukan PHP sambungan dimuatkan.

Kemudian semak semula:

- [Keselamatan](../operations/security.md)
- [Pengguna dan kebenaran](../admin-guide/users-and-permissions.md)
- [Polisi tempahan](../admin-guide/booking-policies.md)
- [Pemberitahuan e-mel](../admin-guide/email.md)