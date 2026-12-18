# 要求

MRBS 1.13.3 是使用 MySQL、MariaDB 或 PostgreSQL 的 PHP 應用程式。安裝前請準備好 Web 伺服器和資料庫。

## 支援平台

| 成分 | 最低限度 | 受到推崇的 |
| --- | --- | --- |
| PHP | 7.2.5 | 目前支援的 PHP 版本 |
| MySQL | 5.5.3 | 5.7.5 或更高版本 |
| 瑪麗亞資料庫 | 相容MySQL版本 | 10.0.2 或更高版本 |
| PostgreSQL | 8.2 | 目前支援的 PostgreSQL 版本 |
| 瀏覽器 | 現代瀏覽器 | 已啟用 JavaScript |

MRBS可以在PHP支援的任何Web伺服器上運行。 Apache、帶有 PHP-FPM 的 nginx 和 IIS 是常見的選擇。

!!! note “版本範圍”

    這些是隨 MRBS 1.13.3 發布的要求。您的作業系統和資料庫供應商可能會強制實施更新的支援版本。

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/AUTHENTICATION.md)

## PHP 擴展

安裝您想要使用的資料庫的擴展，以及下面所需和推薦的擴展。

| 擴大 | 地位 | 目的 |
| --- | --- | --- |
| `iconv` | 必需的 | 字符集轉換和國際化 |
| `pdo_mysql` | MySQL/MariaDB 所需 | 資料庫連線 |
| `pdo_pgsql` | 需要PostgreSQL | 資料庫連線 |
| `intl` | 受到推崇的 | 區域設定感知格式和排序規則 |
| `mbstring` | 受到推崇的 | 多位元組字串處理 |

其他功能可能需要額外的擴充。 LDAP認證需要`ldap`；IMAP認證需要`imap`；有些整合有其自己的要求。

使用以下命令檢查活動命令列 PHP 安裝：

```console
php --version
php --modules
```

Web 伺服器可能使用不同的 PHP 安裝。設定完成後，管理員可以開啟MRBS中的**幫助**來查看Web應用程式使用的PHP版本和載入的擴充。

## 資料庫存取

創造：

- MRBS 的空資料庫；
- 供 MRBS 應用程式使用的資料庫帳戶；以及
- 具有用於安裝和升級的架構變更權限的憑證。

升級帳戶可以與權限較低的應用程式帳戶分開。升級前務必備份資料庫。

## 繼續之前

你應該知道：

- 所預訂會議室／設備的時區；
- 您會使用MySQL/MariaDB 或PostgreSQL；
- 資料庫主機、名稱、使用者名稱和密碼；
- 將提供 MRBS 的公共 URL；和
- 您打算使用哪一個[認證方式](../authentication/index.md)。

繼續[安裝](installation.md)。
