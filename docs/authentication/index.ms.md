# Pilih kaedah pengesahan

Pengesahan menjawab dua soalan berasingan:

1. **Kaedah sesi:** bagaimana MRBS memperoleh dan mengingat identiti pengguna.
2. **Kaedah pengesahan:** cara MRBS mengesahkan kelayakan.

Lalai ialah sesi PHP dan pengesahan pangkalan data:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Sesi berasaskan kuki](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Tahap akses

MRBS mengenali pengguna yang tidak dikenali, pengguna yang disahkan dan pentadbir. Pengesahan mewujudkan identiti; konfigurasi atau kaedah pengesahan yang dipilih menentukan tahap akses.

## Kaedah yang tersedia dalam 1.14.2

| Kaedah | Gunakan apabila |
| --- | --- |
| `db` | MRBS harus mengurus pengguna dan kata laluannya sendiri |
| `db_ext` | Pengguna disimpan dalam pangkalan data SQL yang lain |
| `ldap` | Organisasi mempunyai LDAP atau Active Directory |
| `imap`, `imap_php`, `pop3` | Pelayan mel mengesahkan kelayakan |
| `cas` | Organisasi menggunakan perkhidmatan log masuk tunggal CAS |
| `saml` | Pembekal identiti SAML tersedia melalui SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS harus menggunakan identiti tapak sedia ada |
| `config` | Senarai pengguna kecil yang ditetapkan secara tempatan sudah memadai |
| `ext` | Program luaran yang dipercayai menjalankan pengesahan |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Tiada pengesahan kelayakan diperlukan |

Kaedah `config` tidak lagi menyertakan akaun contoh. Tetapkan pengguna anda sendiri dalam `$auth['user']` di dalam fail `config.inc.php`.

Secara lalai, [POP3](external.md#pop3) dengan USER/PASS memerlukan sambungan yang disulitkan.

!!! warning

    Jangan pilih kaedah pengesahan hanya kerana ia mudah didayakan. Pertimbangkan pemilikan kata laluan, kitaran hayat akaun, keselamatan sambungan, pemetaan pentadbir dan prosedur pemulihan.

## Panduan membuat keputusan

- Untuk pemasangan kendiri, mulakan dengan [pengesahan pangkalan data](database.md).
- Untuk direktori organisasi terurus, gunakan [LDAP](ldap.md).
- Untuk log masuk tunggal yang telah ditetapkan, lihat [pembekal identiti luaran](external.md).
- Elakkan `config` untuk pemasangan yang besar atau menghadap ke internet.
- Gunakan `none` hanya apabila tindakan tempahan sengaja tidak dihadkan dan kawalan lain menyediakan sempadan yang mencukupi.

## Uji sebelum pelancaran

Sahkan log masuk yang berjaya dan tidak berjaya, log keluar, tamat sesi, akaun dilumpuhkan, pemetaan pentadbir dan tingkah laku apabila pembekal identiti tidak tersedia.

Simpan laluan pemulihan yang didokumenkan supaya ralat konfigurasi pembekal identiti tidak mengunci setiap pentadbir secara kekal.