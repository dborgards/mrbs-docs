# Menaik taraf

Rancang peningkatan MRBS sebagai aplikasi dan perubahan pangkalan data.

## Sebelum naik taraf

1. Baca nota keluaran untuk setiap versi yang dipalang.
2. Sandarkan pangkalan data dan sahkan bahawa ia boleh dipulihkan.
3. Sandarkan `config.inc.php`, tema tersuai, fail FAQ tapak dan perubahan setempat yang lain.
4. Catatkan PHP, pangkalan data, pengesahan dan konfigurasi mel semasa.
5. Jadualkan tetingkap penyelenggaraan untuk sistem pengeluaran.

!!! warning

    Jangan tulis ganti pemasangan dan anggap perubahan setempat akan bertahan. Bandingkan konfigurasi anda dengan sampel baharu dan gunakan semula penggantian yang disengajakan.

## Gantikan fail aplikasi

Pasang salinan bersih keluaran baharu. Bawa ke hadapan fail khusus tapak, bukan fail aplikasi lama.

khususnya:

- mulakan dari `config.inc.php-sample` baharu;
- pindahkan nilai yang diperlukan daripada `config.inc.php` lama;
- memohon semula tema tersuai dan kandungan Soalan Lazim dengan sengaja; dan
- jangan gantikan fail lalai baharu dengan salinan lama.

## Peningkatan pangkalan data

MRBS naik taraf menyokong skema sejarah secara automatik apabila aplikasi mula dijalankan. Ia mungkin meminta bukti kelayakan pangkalan data dengan hak untuk mengubah jadual.

Gunakan akaun peningkatan khusus jika akaun masa jalan biasa tidak boleh menukar skema.

## Pengesahan

Selepas menaik taraf, uji:

- log masuk dan keluar;
- akses pentadbir;
- paparan hari, minggu dan bulan;
- buat, edit dan padam;
- tempahan berulang;
- kelulusan dan pendaftaran jika didayakan;
- carian, laporan dan eksport;
- penghantaran e-mel; dan
- latar belakang atau laluan penyepaduan seperti LDAP, SAML atau log masuk CMS.

Semak halaman pentadbir **Help** untuk versi MRBS dan skema yang dijangkakan.

## Balik semula

Pemulihan semula memerlukan kedua-dua fail aplikasi sebelumnya dan sandaran pangkalan data yang serasi. Memulihkan hanya fail boleh meninggalkan aplikasi lama disambungkan ke skema yang lebih baharu.