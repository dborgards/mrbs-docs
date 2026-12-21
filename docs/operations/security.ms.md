# Keselamatan

Keselamatan bergantung pada pelayan web, PHP, pangkalan data, konfigurasi MRBS dan pembekal identiti yang dipilih.

## Pastikan perisian terkini

Versi ini membetulkan kelemahan XSS dalam mesej import kalendar dan paparan cetakan DataTables.

[GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Alih keluar semua salinan lama `checklang.php` daripada direktori web.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.13.x → 1.14.0](upgrading.md) · [Nota keluaran untuk MRBS 1.14.0](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/SECURITY.md)

Simpan PHP, pangkalan data, pelayan web dan sistem pengendalian dalam kitaran hayat vendor yang disokong.

## Lindungi konfigurasi dan penghantaran data

- Layan MRBS melebihi HTTPS.
- Hadkan akses kepada `config.inc.php`.
- Pastikan pangkalan data, SMTP, LDAP, dan bukti kelayakan API di luar kawalan sumber.
- Sahkan TLS rakan sebaya dan nama hos.
- Putar bukti kelayakan selepas pendedahan yang disyaki.

## Keistimewaan pangkalan data

Gunakan akaun pangkalan data aplikasi khusus. Berikan hanya keistimewaan yang diperlukan oleh permohonan itu. Gunakan akaun pengubah skema yang berasingan untuk naik taraf yang praktikal dari segi operasi.

Sandaran mengandungi data tempahan dan pengguna serta memerlukan perlindungan yang sama seperti pangkalan data pengeluaran.

## Akses awam

Semak tingkah laku yang dilog keluar secara eksplisit:

- keterlihatan butiran tempahan;
- tempahan peribadi;
- carian dan laporan awam;
- mod kiosk;
- eksport kalendar; dan
- nama pendaftaran.

Gunakan `$auth['deny_public_access']` apabila semua akses memerlukan sesi.

## Fail pemasangan

Jangan dedahkan utiliti ujian, skrip SQL, sandaran, log atau salinan konfigurasi melalui pelayan web. Fail seperti `testdata.php` adalah untuk ujian dan tidak boleh dihubungi secara terbuka.

## Pembalakan

Log ralat operasi tanpa bukti kelayakan atau kandungan tempahan peribadi. Pengelogan bukti kelayakan dilumpuhkan secara lalai dan harus kekal dilumpuhkan:

```php
$auth['log_credentials'] = false;
```

## Semakan rutin

Semak secara kerap:

- akaun pentadbir;
- kenalan pentadbir lokasi dan bilik;
- kunci laporan awam;
- rahsia pembekal identiti;
- pemulihan sandaran;
- kemas kini pergantungan dan keluaran; dan
- log web dan aplikasi untuk akses yang tidak dijangka.
