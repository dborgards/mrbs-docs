# Nota keluaran untuk MRBS 1.12.2

MRBS 1.12.2 dikeluarkan pada 26 Mei 2026. Manual ini ditulis untuk keluaran itu.

## Keselamatan

Keluaran termasuk:

- pencegahan ubah hala terbuka;
- pembetulan untuk ubah hala terbuka yang berpotensi dalam beberapa laluan;
- pembetulan ubah hala terbuka mod kiosk, dijejaki sebagai CVE-2026-46688; dan
- pembetulan pemalsuan permintaan sisi pelayan berkaitan import, dijejaki sebagai CVE-2026-46382.

## Keserasian dan penyelenggaraan

Perubahan ketara termasuk:

- PHP 8.5 pembetulan keserasian;
- pengesanan yang lebih baik bagi pemandu PDO yang hilang;
- pengesyoran untuk sambungan `intl` dan `mbstring`;
- Kemas kini PHPMailer;
- penambahbaikan pengendalian setempat dan bahasa; dan
- data URL zon waktu dikemas kini.

## Penambahbaikan fungsi

Keluaran menambah atau menambah baik:

- komponen iCalendar;
- import dan eksport medan tersuai;
- nilai lalai untuk medan tersuai kemasukan baharu;
- pengisihan pengguna yang tidak peka huruf besar-besaran;
- pengendalian tempahan-dasar untuk pentadbir; dan
- tingkah laku kiosk dalam pemasangan berbilang tapak.

Untuk sejarah perubahan yang lengkap, baca fail `NEWS` yang dihantar dengan MRBS 1.12.2.

!!! note

    Nota keluaran meringkaskan perubahan; ia bukan pengganti [prosedur naik taraf](../operations/upgrading.md) atau semakan konfigurasi setempat.
