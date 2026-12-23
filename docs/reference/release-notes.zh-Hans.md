# MRBS 1.14.2 发行说明

[升级中](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Cookie 会话](../operations/upgrading.md#cookie-upgrade) · MRBS 会忽略以前公开的默认签名密钥，并默认将 Cookie 会话绑定到客户端 IP 地址。
- 每个 Cookie 会话都保留自己的过期时间。保存会话时不会再向 `variables` 表添加多余的记录。
- [Multisite](../operations/multisite.md) · `site` 只能指定单个目录名。如果值为 `.`、`..`，或名称中含有 `/`、`\` 或空字节，MRBS 将返回 HTTP 403。
- [`$auth['log_credentials']`](../operations/security.md#credentials) · 默认情况下，MRBS 会在错误日志中遮蔽 GET 和 POST 数据中的用户名、密码、密码重置密钥和报表密钥。

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [通过 URL 导入日历](../operations/upgrading.md#calendar-url) · 请使用最终的 HTTP 或 HTTPS 地址。主机名只能解析为公网 IP 地址，且 Web 服务器必须能够直接连接该主机。MRBS 不会跟随重定向。
- MRBS 会阻止通过特制的登录链接重定向到其他网站。
- 用户管理员无法编辑访问级别高于自己的账户。
- MRBS 在通过电子邮件发送详细信息之前，会检查用户是否有权修改原预订。如果更改被回滚，系统会丢弃待发送的通知。
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · 导入日历时，有关新区域、新房间和事件数量的消息现在使用 MessageFormatter。即使没有 `intl`，也可使用 ICU 的单引号语法。

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- 此版本修复了日历导入消息和 DataTables 打印视图中的 XSS 漏洞。
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- [`config`](../authentication/index.md) 不再提供示例账户。请在 `config.inc.php` 的 `$auth['user']` 中自行定义用户。
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- 默认情况下，[LDAP](../authentication/ldap.md) 密码认证需要 LDAPS 或 StartTLS。如果 StartTLS 协商失败，系统始终会拒绝连接。
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- 默认情况下，[POP3](../authentication/external.md#pop3) 的 USER/PASS 认证需要加密连接。
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- 默认情况下，启用认证的 [SMTP](../admin-guide/email.md) 需要 TLS。如果 `$smtp_settings['secure']` 为空，系统将使用 STARTTLS。
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- 请从网站目录中删除所有旧版 `checklang.php` 文件。 请在测试副本上运行 [`check_language.php`](../admin-guide/text-and-translations.md)。只有列在 `$auth['check_language_users']` 中的管理员才能使用此工具。
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- 预订限制、报名人数和密码重置消息现在使用 MessageFormatter。`$vocab_override` 中旧的 `sprintf` 格式仍可使用，但传入具名参数时会出现弃用警告。
- 请将 `$db_login` 和 `$db_password` 保存在网站根目录之外的文件中，并在 [`config.inc.php`](../admin-guide/config-file.md) 中使用绝对路径加载该文件。
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- 导入日历时，MRBS 会先转义文件名再显示，防止跨站脚本攻击（XSS）。 [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- 数据库事务可防止并发请求在同一时间重复预订同一会议室。
- 更改预订类型后，表单会重新检查最长预订时长。请分别设置时间模式和时段模式的例外。
- 使用 PostgreSQL 时可以再次重命名会议室。编辑区域时，错误消息能正确显示特殊字符。 [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- 使用 `ext` 或 `nw` 时，请用数组传递含空格的参数。字符串会按空白字符拆分，即使加上引号也一样。
- 请删除 `$clipped`。月视图仍使用 `$clipped_month`。

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [保留替换标记](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- 使用 `db` 时，必须在 `$url_base` 中设置包含协议、主机名和安装路径的完整公共 URL 才能重置密码。否则登录页会隐藏链接，重置请求也会返回登录页。 [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- 导出 CSV 时，系统会在以 `=`, `+`, `-`, `@`, `TAB`, `CR` 开头的文本前加上单引号。数值保持不变。 [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- 只有预订管理员可以要求提供更多信息。普通用户只能就自己的预订向管理员发送提醒。 [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
