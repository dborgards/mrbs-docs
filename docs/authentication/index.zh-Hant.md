# 選擇身分驗證方法

身分驗證涉及兩個彼此獨立的問題：

1. **Session方法：**MRBS如何取得並記住使用者身分。
2. **驗證方法：**MRBS如何驗證憑證。

預設值是 PHP 會話和資料庫身分驗證：

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Cookie 工作階段](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## 訪問級別

MRBS 區分未知使用者、已通過驗證的使用者和管理員。身分驗證確定使用者身分；設定和所選方法決定存取等級。

## 1.14.2中可用的方法

| 方法 | 使用時 |
| --- | --- |
| `db` | MRBS 應該管理自己的使用者和密碼 |
| `db_ext` | 使用者儲存在另一個 SQL 資料庫中 |
| `ldap` | 組織擁有 LDAP 或 Active Directory |
| `imap`, `imap_php`, `pop3` | 郵件伺服器驗證憑證 |
| `cas` | 該組織使用 CAS 單一登入服務 |
| `saml` | SAML 身分提供者可透過 SimpleSAMLphp 取得 |
| `joomla`, `wordpress`, `wix` | MRBS 應使用現有的網站標識 |
| `config` | 本地設定的小型使用者清單就足夠了 |
| `ext` | 受信任的外部程式執行驗證 |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | 無需憑證驗證 |

`config` 不再提供範例帳號。請在 `config.inc.php` 的 `$auth['user']` 中自行設定使用者。

依預設，[POP3](external.md#pop3) 的 USER/PASS 驗證需要加密連線。

!!! warning

    不要僅僅因為易於啟用而選擇身分驗證方法。考慮密碼所有權、帳戶生命週期、傳輸安全性、管理員映射和復原流程。

## 決策指南

- 對於獨立安裝，請從 [資料庫認證](database.md) 開始。
- 託管組織目錄，請使用 [LDAP](ldap.md)。
- 已建立的單一登錄，請參閱[外部身分提供者](external.md)。
- 對於大型或面向互聯網的安裝，請避免使用`config`。
- 僅在故意不限制預訂操作且其他控制措施提供足夠邊界的情況下使用`none`。

## 推出前測試

驗證成功和不成功的登入、登出、會話到期、停用的帳戶、管理員對映以及身分提供者不可用時的行為。

保留記錄的復原路徑，以便身分提供者設定錯誤不會永久鎖定每個管理員。
