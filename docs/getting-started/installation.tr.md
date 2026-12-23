# Kurulum

Bir MRBS kurulumu üç bölümden oluşur: uygulama dosyaları, veritabanı tabloları ve site yapılandırması.

## 1. Uygulama dosyalarını yükleyin

MRBS 1.14.2 sürümünü indirin ve arşivi web sunucusunun herkese açık belge kökünün dışında açın. `web/` dizininin içeriğini MRBS'nin erişilebilir olacağı adreste yayımlayın.

Örneğin:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

Web sunucusunu, `/var/www/mrbs` uygulama belgesi kökü olacak veya özel bir yol olarak görünecek şekilde yapılandırın.

!!! warning "Yalnızca uygulama dizinini yayınla"

    Sürüm, `web/` dışındaki veritabanı komut dosyalarını ve proje dosyalarını içerir. Kamuya açık olmaları gerekmez.

## 2. Veritabanını oluşturun

=== "MySQL veya MariaDB"

    Veritabanını oluşturun, ardından sürümle birlikte sağlanan şemayı yükleyin:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Bir UTF-8 veritabanı oluşturun ve PostgreSQL şemasını yükleyin:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Uygulamanın veritabanı hesabı için açıkça izin vermeniz gerekiyorsa `grant.pg.sql` dosyasını inceleyin.

Şema komut dosyaları `mrbs_` tablo önekini kullanır. `$db_tbl_prefix` değerini değiştirirseniz aynı öneki şemaya tutarlı bir şekilde uygulayın.

## 3. Yapılandırmayı oluşturun

Örnek dosyayı kopyalayın:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

`config.inc.php`'yi düzenleyin ve en azından saat dilimini ve veritabanı bağlantısını ayarlayın:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

`$db_login` ve `$db_password` değerlerini web kök dizininin dışındaki bir dosyada saklayın. Dosyayı `config.inc.php` içinden mutlak yol kullanarak yükleyin.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

PostgreSQL için şunu kullanın:

```php
$dbsys = "pgsql";
```

Her iki dosya için okuma iznini yalnızca web sunucusu hesabına ve güvenilir yöneticilere verin.

`db` ile parola sıfırlamak için `$url_base` değerine protokol, sunucu adı ve yolu içeren tam genel URL’yi girin. Aksi halde bağlantı gizlenir ve istekler giriş sayfasına yönlendirilir.

## 4. MRBS'yi açın

Yapılandırılmış URL'yi ziyaret edin, örneğin:

```text
https://rooms.example.org/
```

Varsayılan `db` kimlik doğrulama yöntemiyle, MRBS sizden ilk yöneticiyi oluşturmanızı ister. [İlk kurulum](first-setup.md) ile devam edin.

## Yapılandırma sahipliği

`systemdefaults.inc.php` veya `areadefaults.inc.php`'yi düzenlemeyin. Yalnızca geçersiz kılmanız gereken ayarları `config.inc.php`'ye kopyalayın.

Bu ayrım yükseltmeler sırasında önemlidir:

- `systemdefaults.inc.php` uygulama varsayılanlarını içerir;
- `areadefaults.inc.php` yeni oluşturulan alanlar için varsayılanları içerir;
- `config.inc.php` kuruluma özel geçersiz kılmalarınızı içerir.
