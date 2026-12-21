# Carian dan laporan

Carian membantu pengguna menemukan tempahan. Laporan menyediakan hasil berstruktur bagi suatu julat tarikh dan boleh dieksport.

## Cari

Gunakan carian apabila anda mengetahui sebahagian daripada tajuk tempahan, perihalan, pencipta atau medan diindeks lain. Keputusan dinomborkan; saiz halaman lalai dikawal oleh `$search["count"]`.

Medan peribadi dan butiran tempahan kekal tertakluk kepada kawalan akses.

## Laporan

Laporan boleh ditapis oleh:

- julat tarikh;
- lokasi atau bilik;
- jenis tempahan;
- pencipta;
- penerangan atau medan tempahan lain; dan
- medan tersuai ditambahkan pada pangkalan data.

Tempoh laporan lalai ialah 60 hari dalam MRBS 1.14.0.

## Eksport

Bergantung pada laporan dan konfigurasi pemasangan, hasil boleh dimuat turun sebagai CSV, hamparan atau format lain yang disokong.

Entri kalendar juga boleh dieksport sebagai data iCalendar. Ini bertujuan untuk pertukaran dengan pelanggan kalendar dan sistem penjadualan lain.

Eksport CSV menambah tanda petik tunggal di hadapan teks yang bermula dengan `=`, `+`, `-`, `@`, `TAB`, `CR`. Nombor tidak berubah.

```text
@team  →  '@team
-12    →  -12
```

## Laporan awam

Pentadbir boleh mendedahkan laporan yang dipilih tanpa pengesahan biasa menggunakan kunci laporan dan senarai yang dibenarkan. Ini dilumpuhkan secara lalai.

!!! warning

    Akses laporan awam boleh mendedahkan maklumat tempahan. Hadkan lokasi dan bilik yang dibenarkan, gunakan kunci yang tidak boleh diakses dan sahkan keputusan semasa log keluar sebelum menerbitkan pautan.
