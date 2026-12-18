# Area dan ruangan

Area dan ruangan merupakan struktur utama instalasi MRBS.

## Rencanakan hierarki

Gunakan area untuk sumber daya yang berbagi perilaku penjadwalan. Batasan wilayah yang baik antara lain:

- sebuah gedung atau kampus;
- zona waktu;
- sebuah departemen dengan administratornya sendiri;
- jadwal atau resolusi waktu; atau
- pemesanan umum dan kebijakan privasi.

Gunakan ruang untuk sumber daya individu yang dicadangkan orang.

## Pengaturan area

Pengaturan kontrol administrasi wilayah seperti:

- zona waktu;
- penjadwalan berdasarkan waktu atau periode;
- waktu buka dan tutup;
- resolusi slot waktu dan durasi default;
- jendela pemesanan dan pembatalan di muka;
- durasi pemesanan maksimum dan batas penggunaan;
- privasi;
- persetujuan, pengingat, dan konfirmasi;
- pendaftaran; dan
- jenis pemesanan default.

Pengaturan yang disimpan untuk area yang ada disimpan dalam database.

!!! important

    `areadefaults.inc.php` memasok default untuk area **baru**. Mengubahnya tidak memperbarui area yang ada. Edit area yang ada melalui **Ruangan**.

## Pengaturan ruangan

Berikan setiap ruangan nama yang unik dan dapat dikenali. Deskripsi dapat mencakup kapasitas, peralatan, aksesibilitas, atau petunjuk lokasi.

Bidang kontak administrator dapat digunakan untuk pemberitahuan dan manajemen yang didelegasikan. Selalu perbarui alamat, terutama ketika administrator area atau ruangan menerima pesan pemesanan.

## Modus periode

Mode periode menggantikan jam dengan periode bernama, misalnya jam pelajaran atau giliran kerja. Tentukan periode dalam konfigurasi sebelum membuat atau mengubah area yang menggunakannya.

Perubahan pada jadwal langsung dapat memengaruhi tampilan pemesanan yang ada. Rencanakan dan uji perubahan periode yang signifikan sebelum menerapkannya dalam produksi.

## Bidang ruangan khusus

MRBS dapat menampilkan kolom database tambahan pada ruangan. Bidang khusus memerlukan perubahan skema dan konfigurasi untuk label atau opsi pilihan.

Cadangkan database terlebih dahulu dan ikuti aturan bidang khusus dalam dokumen [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/INSTALL.md) asli untuk MRBS 1.13.3.
