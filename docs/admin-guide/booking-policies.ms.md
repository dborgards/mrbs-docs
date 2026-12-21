# Polisi tempahan

Dasar tempahan ditetapkan terutamanya bagi setiap lokasi. Gunakannya untuk menyatakan peraturan operasi dan bukannya bergantung pada pengguna untuk mengingatinya.

## Sempadan masa

Lokasi boleh menentukan:

- notis minimum dan maksimum untuk membuat tempahan;
- notis minimum dan maksimum untuk memadam tempahan;
- tempoh tempahan maksimum;
- tarikh tempahan yang paling awal dan terkini yang dibenarkan;
- hari bekerja dan cuti yang dibenarkan; dan
- apabila tempahan dibuka dalam mod tempoh.

## Had penggunaan

MRBS boleh mengehadkan bilangan tempahan pengguna atau jumlah masa tempahan sepanjang hari, minggu, bulan, tahun atau semua tempahan akan datang.

Had wujud di lokasi dan skop global. Dokumentasikan dasar yang terhasil untuk pengguna, terutamanya apabila beberapa had dikenakan serentak.

## Tempahan serentak

Secara lalai, bilik tidak boleh mengandungi tempahan bertindih. Dasar tambahan boleh menghalang pengguna daripada mengadakan tempahan serentak merentas bilik atau lokasi.

## Kelulusan

Apabila kelulusan didayakan, pentadbir yang bertanggungjawab menyemak tempahan sebelum ia diluluskan. Konfigurasikan penerima pemberitahuan dan sahkan bahawa tempahan yang belum selesai dapat dilihat oleh orang yang betul.

## Tingkah laku pentadbir

Pentadbir biasanya memintas beberapa dasar. MRBS 1.14.0 termasuk konfigurasi untuk menghendaki pentadbir mematuhi dasar tempahan juga.

Gunakan ini apabila dasar mewakili kekangan operasi atau keselamatan sebenar dan bukannya peraturan kemudahan.

## Pengecualian dasar

Jenis tempahan tertentu boleh dikecualikan daripada had terpilih. Pastikan pengecualian sempit dan dokumen sebab ia wujud.

Borang menyemak semula tempoh maksimum apabila jenis tempahan berubah. Tetapkan pengecualian secara berasingan bagi waktu dan tempoh.

```php
$exempt_types['max_duration_secs'] = ['A'];
$exempt_types['max_duration_periods'] = ['B'];
```

## Uji kes sempadan

Untuk setiap peraturan penting, uji:

- tepat pada sempadan yang dibenarkan;
- hanya di luar sempadan;
- siri berulang;
- tempahan berbilang hari;
- pengguna biasa;
- seorang pentadbir; dan
- tempahan dipindahkan antara lokasi.