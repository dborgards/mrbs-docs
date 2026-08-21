# 設定參考

本頁將常見工作對應到 MRBS 1.12.2 的相關設定群組。正式的預設值和詳細註解位於 1.12.2 版本的 `web/systemdefaults.inc.php` 和 `web/areadefaults.inc.php` 中。

## 核心設定

| 任務 | 設定 |
| --- | --- |
| 設定安裝時區 | `$timezone` |
| 選擇MySQL或PostgreSQL | `$dbsys` |
| 設定資料庫存取 | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| 更改表前綴 | `$db_tbl_prefix` |
| 設定基本 URL 行為 | `$url_base`及相關URL設置 |
| 啟用多網站 | `$multisite` |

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

## 電子郵件

| 任務 | 設定 |
| --- | --- |
| 選擇郵件傳送方式 | `$mail_settings['admin_backend']` |
| 寄件人 | `$mail_settings['from']` |
| 預設收件者 | `$mail_settings['recipients']` |
| 預約活動 | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP 連接 | `$smtp_settings` |
| 附加 iCalendar | `$mail_settings['icalendar']` |

## 報告和匯出

| 任務 | 設定 |
| --- | --- |
| 預設報告範圍 | `$default_report_days` |
| CSV 分隔符號和編碼 | `$csv_*`設置 |
| 公開報告密鑰 | `$report_keys_enabled`, `$report_keys` |
| 公共區域/會議室／設備許可名單 | `$report_open_areas`, `$report_open_rooms` |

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
