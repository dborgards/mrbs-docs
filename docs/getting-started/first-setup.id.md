# Pengaturan pertama

Selesaikan langkah-langkah ini sebelum membuka MRBS untuk pengguna biasa.

## Buat administrator pertama

Metode autentikasi default adalah `db`. Pada instalasi baru MRBS meminta Anda membuat akun administrator pertama.

Gunakan akun unik dengan kata sandi yang kuat. Buat akun non-administrator terpisah untuk pemesanan normal daripada menggunakan akun administrator untuk pekerjaan sehari-hari.

Jika Anda memilih metode autentikasi lain, tentukan pemetaan administratornya sebelum melanjutkan. Lihat [Autentikasi](../authentication/index.md).

## Buat sebuah area

**Area** mengelompokkan ruangan yang berbagi lokasi, jadwal, atau kebijakan pemesanan. Contohnya seperti gedung, kantor, kampus, atau koleksi peralatan.

1. Masuk sebagai administrator.
2. Buka **Ruangan**.
3. Tambahkan area.
4. Tetapkan zona waktu, jam buka, resolusi waktu, dan kebijakan pemesanan.
5. Simpan area tersebut.

Pengaturan area yang disimpan dalam database berlaku untuk area tersebut. Perubahan pada `areadefaults.inc.php` atau penggantian yang setara hanya memengaruhi area yang dibuat kemudian.

## Buat sebuah ruangan

Setiap sumber daya yang dapat dipesan direpresentasikan sebagai sebuah ruangan.

1. Buka area dari **Ruangan**.
2. Tambahkan ruangan.
3. Berikan nama dan deskripsi yang jelas.
4. Tambahkan detail kontak atau alamat administrator jika diperlukan.
5. Simpan ruangan.

Ruangan dapat mewakili lebih dari sekadar ruang pertemuan fisik—misalnya kendaraan, peralatan, meja, atau ruang pengajaran.

## Buat pemesanan tes

Buka tampilan kalender, pilih slot waktu yang tersedia, dan buat pemesanan tes singkat. Verifikasi bahwa:

- pemesanan muncul di ruangan dan zona waktu yang diharapkan;
- pemesanan lain yang tumpang tindih ditolak;
- pencipta dapat mengedit atau menghapus pemesanan;
- seorang administrator dapat mengelolanya; dan
- penerima email yang dikonfigurasi menerima pesan.

Hapus pemesanan tes ketika verifikasi selesai.

## Tinjau instalasinya

Sebagai administrator, buka **Help** dan konfirmasi:

- MRBS melaporkan versi 1.12.2;
- sistem database yang diharapkan terhubung;
- metode autentikasi dan sesi yang dimaksud aktif;
- waktu server dan zona waktu ruangan sudah benar; dan
- ekstensi PHP yang diperlukan telah dimuat.

Kemudian tinjau:

- [Keamanan](../operations/security.md)
- [Pengguna dan izin](../admin-guide/users-and-permissions.md)
- [Kebijakan pemesanan](../admin-guide/booking-policies.md)
- [Pemberitahuan email](../admin-guide/email.md)
