# 配置參考

此頁面將常見任務對應到MRBS 1.12.2 中的相關設定群組。權威預設值和詳細註解保留在 1.12.2 版本的`web/systemdefaults.inc.php`和`web/areadefaults.inc.php`中。

## 核心設定

| 任務 | 設定 |
| --- | --- |
| 設定安裝時區 | `$timezone` |
| 選擇MySQL或PostgreSQL | `$dbsys` |
| 配置資料庫存取 | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| 更改表前綴 | `$db_tbl_prefix` |
| 設定基本 URL 行為 | `$url_base`及相關URL設置 |
| 啟用多站點 | `$multisite` |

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

## 身份驗證和訪問

| 任務 | 設定 |
| --- | --- |
| 選擇身份驗證 | `$auth["type"]` |
| 選擇會話方法 | `$auth["session"]` |
| 拒絕登出訪問 | `$auth['deny_public_access']` |
| 限管理員預訂 | `$auth['only_admin_can_book']` |
| 要求管理員遵守政策 | `$auth['admin_must_obey_policies']` |
| 配置LDAP | `$ldap_*`設置 |
| 配置SAML | `$auth['saml']`設置 |

## 電子郵件

| 任務 | 設定 |
| --- | --- |
| 選擇後端 | `$mail_settings['admin_backend']` |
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
| 公共區域/房間許可名單 | `$report_open_areas`, `$report_open_rooms` |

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

透過 Web 介面配置現有區域。
