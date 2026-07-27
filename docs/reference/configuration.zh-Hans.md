# 配置参考

本页将常见任务对应到 MRBS 1.12.2 的相关设置组。正式的默认值和详细注释位于 1.12.2 版本的 `web/systemdefaults.inc.php` 和 `web/areadefaults.inc.php` 中。

## 核心设置

| 任务 | 设置 |
| --- | --- |
| 设置安装时区 | `$timezone` |
| 选择MySQL或PostgreSQL | `$dbsys` |
| 配置数据库访问 | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| 更改表前缀 | `$db_tbl_prefix` |
| 设置基本 URL 行为 | `$url_base`及相关URL设置 |
| 启用多站点 | `$multisite` |

## 日历及显示

| 任务 | 设置 |
| --- | --- |
| 默认视图 | `$default_view` |
| 一周开始 | `$weekstarts` |
| 工作日工作 | `$weekdays` |
| 迷你日历 | `$display_mincals` |
| 时间轴 | `$show_timeline` |
| 日期和时间格式 | `$datetime_formats` |
| 信息亭模式 | `$kiosk_mode_enabled` |

## 身份验证和访问

| 任务 | 设置 |
| --- | --- |
| 选择身份验证 | `$auth["type"]` |
| 选择会话方法 | `$auth["session"]` |
| 拒绝登出访问 | `$auth['deny_public_access']` |
| 仅限管理员预订 | `$auth['only_admin_can_book']` |
| 要求管理员遵守政策 | `$auth['admin_must_obey_policies']` |
| 配置LDAP | `$ldap_*`设置 |
| 配置SAML | `$auth['saml']`设置 |

## 电子邮件

| 任务 | 设置 |
| --- | --- |
| 选择邮件发送方式 | `$mail_settings['admin_backend']` |
| 发件人 | `$mail_settings['from']` |
| 默认收件人 | `$mail_settings['recipients']` |
| 预订活动 | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP 连接 | `$smtp_settings` |
| 附加 iCalendar | `$mail_settings['icalendar']` |

## 报告和导出

| 任务 | 设置 |
| --- | --- |
| 默认报告范围 | `$default_report_days` |
| CSV 分隔符和编码 | `$csv_*`设置 |
| 公开报告密钥 | `$report_keys_enabled`, `$report_keys` |
| 公共区域/房间许可名单 | `$report_open_areas`, `$report_open_rooms` |

## 区域默认值

`web/areadefaults.inc.php` 包含以下新区域默认值：

- 时间或周期模式；
- 决议和开放时间；
- 提前和期限限制；
- 使用限制；
- 隐私；
- 审批、提醒、确认；
- 注册；和
- 预订类型。

通过 Web 界面配置现有区域。
