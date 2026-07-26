# Pemesanan berulang

Pemesanan berulang membuat rangkaian dari satu formulir pemesanan. Mereka berguna untuk rapat tim mingguan, tinjauan bulanan, periode pengajaran, dan acara rutin lainnya.

## Buat seri

Kapan kekambuhan tersedia:

1. Buat pemesanan seperti biasa.
2. Aktifkan opsi ulangi.
3. Pilih pola dan interval pengulangan.
4. Tetapkan tanggal akhir seri.
5. Tinjau tanggal yang dihasilkan dan simpan.

Pola persis yang ditawarkan bergantung pada mode kalender yang dikonfigurasi.

## Posisi bulanan

MRBS membedakan antara hari kerja bernomor dan hari kerja terakhir dalam suatu bulan.

- **Senin Kelima** hanya terjadi pada bulan yang berisi lima hari Senin.
- **Senin lalu** menggunakan hari Senin keempat ketika satu bulan hanya ada empat.

Perbedaan yang sama juga berlaku ketika menghitung mundur dari akhir bulan.

## Konflik dan batasan

Setiap kejadian yang dihasilkan diperiksa. Suatu rangkaian bisa gagal jika:

- satu atau lebih tanggal bertentangan dengan pemesanan yang sudah ada;
- suatu kejadian yang melanggar kebijakan daerah;
- rangkaian tersebut melebihi jumlah entri maksimum yang dikonfigurasi; atau
- tanggal akhir yang diminta berada di luar jendela pemesanan yang diizinkan.

MRBS 1.12.2 defaultnya adalah maksimum 366 entri yang dihasilkan. Administrator dapat mengubah `$max_rep_entrys`, namun harus menjaga batasan praktis untuk mencegah rangkaian besar yang tidak disengaja.

## Mengubah atau menghapus rangkaian

Saat mengedit atau menghapus pemesanan berulang, MRBS membedakan antara kejadian tunggal dan rangkaian.

Gunakan perubahan kejadian tunggal untuk pengecualian seperti rapat yang dipindahkan. Ganti rangkaiannya bila jadwalnya sendiri sudah berubah.

!!! warning

    Sebelum menghapus atau mengubah secara substansial rangkaian yang sudah berjalan lama, verifikasi apakah kejadian individual telah diubah. Tindakan menyeluruh dapat memengaruhi lebih banyak pemesanan daripada yang diharapkan.