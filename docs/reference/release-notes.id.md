# Catatan rilis MRBS 1.12.2

MRBS 1.12.2 dirilis pada 26 Mei 2026. Panduan ini ditulis untuk rilis tersebut.

## Keamanan

Rilisan ini meliputi:

- pencegahan pengalihan terbuka;
- perbaikan untuk potensi pengalihan terbuka di beberapa jalur;
- perbaikan pengalihan terbuka mode kios, dilacak sebagai CVE-2026-46688; dan
- perbaikan pemalsuan permintaan sisi server terkait impor, dilacak sebagai CVE-2026-46382.

## Kompatibilitas dan pemeliharaan

Perubahan penting meliputi:

- PHP 8.5 perbaikan kompatibilitas;
- peningkatan deteksi driver PDO yang hilang;
- rekomendasi untuk ekstensi `intl` dan `mbstring`;
- pembaruan PHPMailer;
- peningkatan penanganan lokal dan bahasa; dan
- data URL zona waktu yang diperbarui.

## Peningkatan fungsional

Rilis ini menambah atau meningkatkan:

- komponen iCalendar;
- impor dan ekspor bidang adat;
- nilai default untuk bidang khusus entri baru;
- penyortiran pengguna yang tidak peka huruf besar-kecil;
- penanganan kebijakan pemesanan untuk administrator; dan
- perilaku kios dalam instalasi multisite.

Untuk riwayat perubahan selengkapnya, baca file `NEWS` yang dikirimkan bersama MRBS 1.12.2.

!!! note

    Catatan rilis merangkum perubahan; mereka bukan pengganti [prosedur peningkatan](../operations/upgrading.md) atau tinjauan konfigurasi lokal.
