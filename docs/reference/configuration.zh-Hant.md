# 設定參考

本頁將常見工作對應到 MRBS 1.14.2 的相關設定群組。正式的預設值和詳細註解位於 1.14.2 版本的 `web/systemdefaults.inc.php` 和 `web/areadefaults.inc.php` 中。

## 核心設定

| 任務 | 設定 |
| --- | --- |
| 設定安裝時區 | `$timezone` |
| 選擇MySQL或PostgreSQL | `$dbsys` |
| 設定資料庫存取 | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| 更改表前綴 | `$db_tbl_prefix` |
| 設定基本 URL 行為 | `$url_base`及相關URL設置 |
| 啟用多網站 | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[密碼重設](../authentication/database.md)

使用 `db` 時，請在 `$url_base` 設定包含通訊協定、主機名稱和安裝路徑的完整公開 URL，才能重設密碼。否則登入頁面會隱藏連結，重設要求也會導回登入頁面。

## 日曆及顯示

| 任務 | 設定 |
| --- | --- |
| 預設視圖 | `$default_view` |
| 一週開始 | `$weekstarts` |
| 工作日工作 | `$weekdays` |
| 迷你日曆 | `$display_mincals` |
| 時間軸 | `$show_timeline` |
| 日期和時間格式 | `$datetime_formats` |
| 資訊亭模式 | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

請移除 `$clipped`。月檢視仍使用 `$clipped_month`。

## 身分驗證和訪問

| 任務 | 設定 |
| --- | --- |
| 選擇身分驗證 | `$auth["type"]` |
| 選擇會話方法 | `$auth["session"]` |
| 拒絕登出訪問 | `$auth['deny_public_access']` |
| 限管理員預訂 | `$auth['only_admin_can_book']` |
| 要求管理員遵守政策 | `$auth['admin_must_obey_policies']` |
| 設定LDAP | `$ldap_*`設置 |
| 設定SAML | `$auth['saml']`設置 |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · 密碼重設 | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

24 小時後的第一次要求會更新使用者資料。將間隔設為 0 即可關閉此功能。使用 PHP 內建處理常式時，MRBS 不會加密工作階段資料。

## 電子郵件

| 任務 | 設定 |
| --- | --- |
| 選擇郵件傳送方式 | `$mail_settings['admin_backend']` |
| 寄件人 | `$mail_settings['from']` |
| 預設收件者 | `$mail_settings['recipients']` |
| 預約活動 | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP 連接 | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| 附加 iCalendar | `$mail_settings['icalendar']` |

## 報告和匯出

| 任務 | 設定 |
| --- | --- |
| 預設報告範圍 | `$default_report_days` |
| CSV 分隔符號和編碼 | `$csv_*`設置 |
| 公開報告密鑰 | `$report_keys_enabled`, `$report_keys` |
| 公共區域/會議室／設備許可名單 | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## 區域預設值

`web/areadefaults.inc.php` 包含以下新區域預設值：

- 時間或週期模式；
- 決議和開放時間；
- 提前和期限限制；
- 使用限制；
- 隱私；
- 審批、提醒、確認；
- 註冊；和
- 預訂類型。

透過 Web 介面設定現有區域。

[預訂政策](../admin-guide/booking-policies.md) · `$exempt_types`
