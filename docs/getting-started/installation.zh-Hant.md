# 安裝

MRBS 安裝包含三個部分：應用程式檔案、資料庫資料表和網站設定。

## 1.安裝應用程式文件

下載 MRBS 1.14.2，並將其解壓縮到 Web 伺服器公開文件根目錄之外。把 `web/` 目錄內容發布到預計提供 MRBS 服務的 URL。

例如：

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

設定 Web 伺服器，使 `/var/www/mrbs` 成為應用程式文件根目錄或公開為專用路徑。

!!! warning “僅發布應用程式目錄”

    此版本包含`web/`以外的資料庫腳本和專案文件。它們不需要可供公眾訪問。

## 2.建立資料庫

=== “MySQL 或 MariaDB”

    建立資料庫，然後載入隨版本提供的架構：

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    建立一個 UTF-8 資料庫並載入 PostgreSQL 架構：

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    如果應用程式資料庫帳戶需要明確授予權限，請檢查 `grant.pg.sql`。

架構腳本使用 `mrbs_` 表前綴。如果更改 `$db_tbl_prefix`，請將相同的前綴一致地應用於架構。

## 3. 建立設定

複製範例檔案：

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

編輯 `config.inc.php` 並且至少設定時區與資料庫連線：

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

請將 `$db_login` 和 `$db_password` 儲存在網站根目錄以外的檔案中，並在 `config.inc.php` 中使用絕對路徑載入該檔案。

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

對於 PostgreSQL，請使用：

```php
$dbsys = "pgsql";
```

只允許 Web 伺服器帳號及受信任的管理員讀取這兩個檔案。

使用 `db` 時，請在 `$url_base` 設定包含通訊協定、主機名稱和安裝路徑的完整公開 URL，才能重設密碼。否則登入頁面會隱藏連結，重設要求也會導回登入頁面。

## 4.打開MRBS

存取設定好的URL，例如：

```text
https://rooms.example.org/
```

使用預設的 `db` 驗證方法，MRBS 會提示您建立第一個管理員。繼續[首次設定](first-setup.md)。

## 設定所有權

請勿編輯 `systemdefaults.inc.php` 或 `areadefaults.inc.php`。僅將需要覆蓋的設定複製到`config.inc.php`。

這種分離在升級過程中很重要：

- `systemdefaults.inc.php` 包含應用程式預設值；
- `areadefaults.inc.php` 包含新建立區域的預設值；
- `config.inc.php` 包含您的安裝特定的覆蓋範圍。
