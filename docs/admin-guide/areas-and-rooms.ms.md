# Lokasi dan bilik

Lokasi dan bilik merupakan unsur teras dalam pemasangan MRBS.

## Rancang hierarki

Gunakan lokasi untuk sumber yang berkongsi tingkah laku penjadualan. Sempadan lokasi yang baik termasuk:

- bangunan atau kampus;
- zon waktu;
- jabatan dengan pentadbirnya sendiri;
- jadual waktu atau resolusi masa; atau
- dasar tempahan dan privasi biasa.

Gunakan bilik untuk sumber individu yang dikhaskan oleh orang ramai.

## Tetapan lokasi

Pentadbiran lokasi mengawal tetapan seperti:

- zon waktu;
- penjadualan berasaskan masa atau berdasarkan tempoh;
- waktu buka dan tutup;
- resolusi slot masa dan tempoh lalai;
- tetingkap tempahan awal dan pembatalan;
- tempoh tempahan maksimum dan had penggunaan;
- privasi;
- kelulusan, peringatan dan pengesahan;
- pendaftaran; dan
- jenis tempahan lalai.

Tetapan yang disimpan untuk lokasi sedia ada disimpan dalam pangkalan data.

!!! important

    `areadefaults.inc.php` membekalkan lalai untuk lokasi **baharu**. Menukarnya tidak mengemas kini lokasi sedia ada. Edit lokasi sedia ada melalui **Bilik**.

## Tetapan bilik

Beri setiap bilik nama yang unik dan boleh dikenali. Perihalan boleh termasuk kapasiti, peralatan, kebolehaksesan atau arahan lokasi.

Medan hubungan pentadbir boleh digunakan untuk pemberitahuan dan pengurusan yang diwakilkan. Pastikan alamat terkini, terutamanya apabila pentadbir lokasi atau bilik menerima mesej tempahan.

## Mod tempoh

Mod tempoh menggantikan masa jam dengan slot yang dinamakan, seperti pelajaran atau syif. Tentukan tempoh dalam konfigurasi sebelum membuat atau menukar lokasi yang menggunakannya.

Perubahan kepada jadual waktu langsung boleh menjejaskan cara tempahan sedia ada dipaparkan. Rancang dan uji perubahan tempoh yang ketara sebelum menggunakannya dalam pengeluaran.

## Medan bilik tersuai

MRBS boleh memaparkan lajur pangkalan data tambahan pada bilik. Medan tersuai memerlukan perubahan skema dan konfigurasi untuk label atau pilihan pemilihan.

Sandarkan pangkalan data dahulu dan ikut peraturan medan tersuai dalam dokumen [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/INSTALL.md) asal untuk MRBS 1.14.0.
