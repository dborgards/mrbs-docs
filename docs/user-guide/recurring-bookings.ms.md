# Tempahan berulang

Tempahan berulang membuat satu siri daripada satu borang tempahan. Ia berguna untuk mesyuarat pasukan mingguan, ulasan bulanan, tempoh pengajaran dan acara biasa yang lain.

## Buat satu siri

Apabila pengulangan tersedia:

1. Buat tempahan seperti biasa.
2. Dayakan pilihan ulangan.
3. Pilih corak berulang dan selang.
4. Tetapkan tarikh tamat siri.
5. Semak tarikh yang dijana dan simpan.

Corak tepat yang ditawarkan bergantung pada mod kalendar yang dikonfigurasikan.

## Jawatan bulanan

MRBS membezakan antara hari kerja bernombor dan hari minggu terakhir dalam sebulan.

- **Isnin Kelima** mencipta kejadian hanya dalam bulan yang mengandungi lima hari Isnin.
- **Isnin lepas** menggunakan Isnin keempat apabila sebulan hanya mempunyai empat.

Perbezaan yang sama berlaku apabila mengira ke belakang dari akhir bulan.

## Konflik dan had

Setiap kejadian yang dijana disemak. Satu siri boleh gagal apabila:

- satu atau lebih tarikh bercanggah dengan tempahan sedia ada;
- kejadian melanggar dasar kawasan;
- siri tersebut melebihi bilangan entri maksimum yang dikonfigurasikan; atau
- tarikh tamat yang diminta adalah di luar tetingkap tempahan yang dibenarkan.

MRBS 1.12.2 lalai kepada maksimum 366 entri yang dijana. Pentadbir boleh menukar `$max_rep_entrys`, tetapi harus mengekalkan had praktikal untuk mengelakkan siri besar yang tidak disengajakan.

## Tukar atau padamkan siri

Apabila mengedit atau memadam tempahan berulang, MRBS membezakan antara kejadian tunggal dan siri.

Gunakan perubahan satu kejadian untuk pengecualian seperti mesyuarat yang dialihkan. Tukar siri apabila jadual itu sendiri telah berubah.

!!! warning

    Sebelum memadamkan atau mengubah banyak siri yang telah lama berjalan, sahkan sama ada kejadian individu telah diubah suai. Tindakan seluruh siri mungkin menjejaskan lebih banyak tempahan daripada yang dimaksudkan.