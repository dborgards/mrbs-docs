# 升級中

請將 MRBS 升級視為同時涉及應用程式和資料庫的變更。

## 升級前

1. 閱讀每個交叉版本的發行說明。
2. 備份資料庫並驗證是否可以還原。
3. 備份 `config.inc.php`、自訂主題、網站常見問題檔案和其他本地變更。
4. 記錄目前的PHP、資料庫、身分驗證和郵件設定。
5. 為生產系統安排維護時段。

!!! warning

    不要覆蓋安裝並假設本地變更將保留。將您的設定與新範例進行比較並重新套用有意覆蓋。

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 發行說明](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Cookie 工作階段](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- 如果未設定 `$auth['session_cookie']['secret']`、值為空白或仍使用舊的預設值，MRBS 會隨機產生簽章金鑰並儲存在資料庫中。使用者必須重新登入。
- `$auth['session_cookie']['include_ip']` 現已生效。使用預設值 `true` 時，IP 位址變更後必須重新登入。只有在位址頻繁變更影響使用時才設為 `false`。

## 1.14.0 → 1.14.1 {#calendar-url}

**透過 URL 匯入行事曆**

請使用最終的 HTTP 或 HTTPS 網址。主機名稱只能解析為公用 IP 位址，且網頁伺服器必須能直接連線至該主機。MRBS 不會跟隨重新導向。

若行事曆位於內部網路或使用私人位址，請先下載行事曆，再以檔案方式匯入。

## 1.13.x → 1.14.0

- 請從網站目錄中移除所有舊版 `checklang.php` 檔案。 請在測試用的副本上執行 [`check_language.php`](../admin-guide/text-and-translations.md)。只有列在 `$auth['check_language_users']` 中的管理員才能使用此工具。
- [`config`](../authentication/index.md) 不再提供範例帳號。請在 `config.inc.php` 的 `$auth['user']` 中自行設定使用者。
- 依預設，[LDAP](../authentication/ldap.md) 密碼驗證需要 LDAPS 或 StartTLS。若 StartTLS 協商失敗，系統一律拒絕連線。
- 依預設，[POP3](../authentication/external.md#pop3) 的 USER/PASS 驗證需要加密連線。
- 依預設，啟用驗證的 [SMTP](../admin-guide/email.md) 需要 TLS。若 `$smtp_settings['secure']` 為空，系統會使用 STARTTLS。

!!! warning

    請讓下列例外選項維持停用狀態。啟用這些選項可能導致密碼在網路傳輸過程中外洩。

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

使用 `db` 時，請在 `$url_base` 設定包含通訊協定、主機名稱和安裝路徑的完整公開 URL，才能重設密碼。否則登入頁面會隱藏連結，重設要求也會導回登入頁面。

```php
$url_base = "https://example.org/mrbs";
```

- 使用 `ext` 或 `nw` 時，請用陣列傳遞含空格的引數。即使加上引號，字串仍會依空白字元分割。
- 匯出 CSV 時，系統會在以 `=`, `+`, `-`, `@`, `TAB`, `CR` 開頭的文字前加上單引號。數值維持不變。
- 請移除 `$clipped`。月檢視仍使用 `$clipped_month`。

[外部程式](../authentication/external.md) · [搜尋和報告](../user-guide/search-and-reports.md)

## 替換應用程式文件

請將 `web/` 的內容安裝到新目錄。覆寫舊目錄可能會留下過時的檔案。

特別是：

- 從新的`config.inc.php-sample`開始；
- 從舊的`config.inc.php`轉移所需的值；
- 故意重新套用自訂主題和常見問題內容；和
- 不要用舊副本取代新的預設檔。

## 資料庫升級

標準資料庫結構仍為版本 82。請勿再次執行安裝指令碼。

MRBS 會在應用程式首次執行時自動升級受支援的舊版綱要，並可能要求具備變更資料表權限的資料庫認證資訊。

如果應用程式的一般資料庫帳戶無法變更綱要，請使用專用的升級帳戶。

## 驗證

檢查密碼重設郵件中連結的主機和路徑。在兩個工作階段同時預約同一間會議室的同一時段，應該只有一筆預約成功。

升級後測試：

- 登入和登出；
- 管理員存取權限；
- 日、週、月視圖；
- 建立、編輯和刪除；
- 定期預約；
- 批准和註冊（如果啟用）；
- 搜尋、報告和匯出；
- 電子郵件發送；和
- 後台或整合路徑，例如LDAP、SAML或CMS登入。

檢查管理員**幫助**頁面以取得預期的MRBS和架構版本。

## 復原

回滾需要以前的應用程式檔案和相容的資料庫備份。僅恢復檔案可能會使舊應用程式連接到較新的架構。
