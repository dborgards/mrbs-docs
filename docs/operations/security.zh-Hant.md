# 安全性

系統安全取決於 Web 伺服器、PHP、資料庫、MRBS 設定以及所選的身分提供者。

## 保持軟體最新

- **1.14.2** · MRBS 會忽略先前公開的預設簽章金鑰，並預設將 Cookie 工作階段綁定至用戶端的 IP 位址。
- **1.14.1** · MRBS 會阻擋透過特製登入連結重新導向至其他網站的行為。
- **1.14.0** · 此版本修正了匯入行事曆時的訊息和 DataTables 列印檢視中的 XSS 漏洞。
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    請從網站目錄中移除所有舊版 `checklang.php` 檔案。
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 發行說明](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

將PHP、資料庫、Web 伺服器和作業系統保持在支援的供應商生命週期內。

## 保護設定和傳輸

- 服務MRBS超過HTTPS。
- 限制對`config.inc.php`的存取。
- 將資料庫、SMTP、LDAP 和 API 憑證置於原始碼控制之外。
- 驗證 TLS 對等點和主機名稱。
- 疑似暴露後輪換憑證。

## 資料庫權限

為應用程式使用專用資料庫帳戶，並只授予必要的權限。在維運條件允許時，升級期間的綱要變更應使用另一個帳戶。

備份包含預訂和使用者資料，需要與生產資料庫相同的保護。

## 公共訪問

明確檢查註銷行為：

- 預訂詳情可見性；
- 私人預訂；
- 搜尋和公開報告；
- 資訊亭模式；
- 日曆導出；和
- 註冊名稱。

當所有訪問都需要會話時，請使用`$auth['deny_public_access']`。

## 安裝檔案

不要透過 Web 伺服器公開測試公用程式、SQL 腳本、備份、日誌或設定副本。 `testdata.php` 等文件用於測試，不得公開存取。

## 記錄

記錄沒有憑證或私人預訂內容的操作錯誤。憑證日誌記錄預設為停用狀態，並且應保持停用狀態：
{: #credentials }

```php
$auth['log_credentials'] = false;
```

依預設，MRBS 會在錯誤記錄中遮蔽 GET 和 POST 資料中的使用者名稱、密碼、密碼重設金鑰及報表金鑰。

## 例行審查

定期回顧：

- 管理員帳戶；
- 區域和會議室／設備管理員聯絡人；
- 公開報告密鑰；
- 身分提供者的秘密；
- 備份恢復；
- 依賴項和版本更新；和
- Web 和應用程式日誌以防止意外存取。
