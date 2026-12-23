# MRBS 1.14.2 發行說明

[升級中](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Cookie 工作階段](../operations/upgrading.md#cookie-upgrade) · MRBS 會忽略先前公開的預設簽章金鑰，並預設將 Cookie 工作階段綁定至用戶端的 IP 位址。
- 每個 Cookie 工作階段都保有各自的到期時間。儲存工作階段時不會再於 `variables` 資料表中新增多餘的資料列。
- [Multisite](../operations/multisite.md) · `site` 只能指定單一目錄名稱。若值為 `.`、`..`，或名稱包含 `/`、`\` 或空位元組，MRBS 會傳回 HTTP 403。
- [`$auth['log_credentials']`](../operations/security.md#credentials) · 依預設，MRBS 會在錯誤記錄中遮蔽 GET 和 POST 資料中的使用者名稱、密碼、密碼重設金鑰及報表金鑰。

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [透過 URL 匯入行事曆](../operations/upgrading.md#calendar-url) · 請使用最終的 HTTP 或 HTTPS 網址。主機名稱只能解析為公用 IP 位址，且網頁伺服器必須能直接連線至該主機。MRBS 不會跟隨重新導向。
- MRBS 會阻擋透過特製登入連結重新導向至其他網站的行為。
- 使用者管理員無法編輯存取層級比自己高的帳號。
- MRBS 在透過電子郵件傳送詳細資料之前，會先檢查使用者是否有權修改原始預訂。若交易回復原狀，系統會捨棄待傳送的通知。
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · 匯入行事曆時，有關新區域、新房間及事件數量的訊息現在使用 MessageFormatter。即使沒有 `intl`，也能使用 ICU 的單引號語法。

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- 此版本修正了匯入行事曆時的訊息和 DataTables 列印檢視中的 XSS 漏洞。
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- [`config`](../authentication/index.md) 不再提供範例帳號。請在 `config.inc.php` 的 `$auth['user']` 中自行設定使用者。
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- 依預設，[LDAP](../authentication/ldap.md) 密碼驗證需要 LDAPS 或 StartTLS。若 StartTLS 協商失敗，系統一律拒絕連線。
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- 依預設，[POP3](../authentication/external.md#pop3) 的 USER/PASS 驗證需要加密連線。
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- 依預設，啟用驗證的 [SMTP](../admin-guide/email.md) 需要 TLS。若 `$smtp_settings['secure']` 為空，系統會使用 STARTTLS。
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- 請從網站目錄中移除所有舊版 `checklang.php` 檔案。 請在測試用的副本上執行 [`check_language.php`](../admin-guide/text-and-translations.md)。只有列在 `$auth['check_language_users']` 中的管理員才能使用此工具。
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- 預約限制、報名人數和密碼重設訊息現在使用 MessageFormatter。`$vocab_override` 中舊的 `sprintf` 格式仍可使用，但傳入具名參數時會出現淘汰警告。
- 請將 `$db_login` 和 `$db_password` 儲存在網站根目錄以外的檔案中，並在 [`config.inc.php`](../admin-guide/config-file.md) 中使用絕對路徑載入該檔案。
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- 匯入行事曆時，MRBS 會先將檔名中的特殊字元轉義再顯示，以防範跨網站指令碼攻擊（XSS）。 [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- 資料庫交易可避免同時送出的要求在同一時段重複預約同一間會議室。
- 變更預約類型後，表單會重新檢查最長預約時間。請分別設定時間模式和時段模式的例外。
- 使用 PostgreSQL 時可再次重新命名會議室。編輯區域時，錯誤訊息會正確顯示特殊字元。 [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- 使用 `ext` 或 `nw` 時，請用陣列傳遞含空格的引數。即使加上引號，字串仍會依空白字元分割。
- 請移除 `$clipped`。月檢視仍使用 `$clipped_month`。

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [保留替換標記](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- 使用 `db` 時，請在 `$url_base` 設定包含通訊協定、主機名稱和安裝路徑的完整公開 URL，才能重設密碼。否則登入頁面會隱藏連結，重設要求也會導回登入頁面。 [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- 匯出 CSV 時，系統會在以 `=`, `+`, `-`, `@`, `TAB`, `CR` 開頭的文字前加上單引號。數值維持不變。 [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- 只有預約管理員可要求提供更多資訊。一般使用者只能針對自己的預約傳送提醒。 [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
