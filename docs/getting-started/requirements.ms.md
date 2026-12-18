# Keperluan

MRBS 1.13.3 ialah aplikasi PHP disokong oleh MySQL, MariaDB atau PostgreSQL. Sediakan pelayan aplikasi dan pangkalan data sebelum memasang fail.

## Platform yang disokong

| Komponen | minimum | Disyorkan |
| --- | --- | --- |
| PHP | 7.2.5 | Keluaran PHP yang disokong pada masa ini |
| MySQL | 5.5.3 | 5.7.5 atau lebih baru |
| MariaDB | Keluaran MySQL yang serasi | 10.0.2 atau lebih baru |
| PostgreSQL | 8.2 | Keluaran PostgreSQL yang disokong pada masa ini |
| pelayar | Pelayar moden | JavaScript didayakan |

MRBS boleh dijalankan di bawah mana-mana pelayan web yang disokong oleh PHP. Apache, nginx dengan PHP-FPM, dan IIS ialah pilihan biasa.

!!! note "Skop versi"

    Ini adalah keperluan yang diterbitkan dengan MRBS 1.13.3. Sistem pengendalian dan vendor pangkalan data anda mungkin mengenakan versi yang disokong yang lebih baharu.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/AUTHENTICATION.md)

## PHP sambungan

Pasang sambungan untuk pangkalan data yang anda ingin gunakan, bersama-sama dengan sambungan yang diperlukan dan disyorkan di bawah.

| Sambungan | Status | Tujuan |
| --- | --- | --- |
| `iconv` | Diperlukan | Penukaran set aksara dan pengantarabangsaan |
| `pdo_mysql` | Diperlukan untuk MySQL/MariaDB | Sambungan pangkalan data |
| `pdo_pgsql` | Diperlukan untuk PostgreSQL | Sambungan pangkalan data |
| `intl` | Disyorkan | Pemformatan dan penyusunan sedar setempat |
| `mbstring` | Disyorkan | Pengendalian rentetan berbilangbait |

Ciri lain boleh memerlukan sambungan tambahan. LDAP keperluan pengesahan `ldap`; Pengesahan IMAP memerlukan `imap`; dan beberapa penyepaduan mempunyai keperluan mereka sendiri.

Semak pemasangan baris arahan aktif PHP dengan:

```console
php --version
php --modules
```

Pelayan web mungkin menggunakan pemasangan PHP yang berbeza. Selepas persediaan, pentadbir boleh membuka **Help** dalam MRBS untuk melihat versi PHP dan pelanjutan yang dimuatkan yang digunakan oleh aplikasi web.

## Akses pangkalan data

Buat:

- pangkalan data kosong untuk MRBS;
- akaun pangkalan data yang boleh digunakan oleh aplikasi MRBS; dan
- kelayakan dengan hak menukar skema untuk pemasangan dan peningkatan.

Akaun peningkatan boleh diasingkan daripada akaun aplikasi yang mempunyai keistimewaan yang lebih rendah. Sentiasa sandarkan pangkalan data sebelum naik taraf.

## Sebelum meneruskan

Anda patut tahu:

- zon waktu bilik yang ditempah;
- sama ada anda akan menggunakan MySQL/MariaDB atau PostgreSQL;
- hos pangkalan data, nama, nama pengguna dan kata laluan;
- URL awam di mana MRBS akan disampaikan; dan
- yang [kaedah pengesahan](../authentication/index.md) yang anda ingin gunakan.

Teruskan dengan [Pemasangan](installation.md).
