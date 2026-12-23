# 升级中

请将 MRBS 升级视为同时涉及应用程序和数据库的变更。

## 升级前

1. 阅读每个交叉版本的发行说明。
2. 备份数据库并验证是否可以恢复。
3. 备份 `config.inc.php`、自定义主题、站点常见问题解答文件和其他本地更改。
4. 记录当前的PHP、数据库、身份验证和邮件配置。
5. 为生产系统安排维护时段。

!!! warning

    不要覆盖安装并假设本地更改将保留。将您的配置与新示例进行比较并重新应用有意覆盖。

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 发行说明](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Cookie 会话](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- 如果未设置 `$auth['session_cookie']['secret']`、值为空或仍使用旧的默认值，MRBS 会生成随机签名密钥并将其保存在数据库中。用户需要重新登录。
- `$auth['session_cookie']['include_ip']` 现已生效。采用默认值 `true` 时，IP 地址变更后需要重新登录。仅在地址频繁变更影响使用时才设为 `false`。

## 1.14.0 → 1.14.1 {#calendar-url}

**通过 URL 导入日历**

请使用最终的 HTTP 或 HTTPS 地址。主机名只能解析为公网 IP 地址，且 Web 服务器必须能够直接连接该主机。MRBS 不会跟随重定向。

对于位于内部网络或使用私有地址的日历，请先下载日历，再以文件形式导入。

## 1.13.x → 1.14.0

- 请从网站目录中删除所有旧版 `checklang.php` 文件。 请在测试副本上运行 [`check_language.php`](../admin-guide/text-and-translations.md)。只有列在 `$auth['check_language_users']` 中的管理员才能使用此工具。
- [`config`](../authentication/index.md) 不再提供示例账户。请在 `config.inc.php` 的 `$auth['user']` 中自行定义用户。
- 默认情况下，[LDAP](../authentication/ldap.md) 密码认证需要 LDAPS 或 StartTLS。如果 StartTLS 协商失败，系统始终会拒绝连接。
- 默认情况下，[POP3](../authentication/external.md#pop3) 的 USER/PASS 认证需要加密连接。
- 默认情况下，启用认证的 [SMTP](../admin-guide/email.md) 需要 TLS。如果 `$smtp_settings['secure']` 为空，系统将使用 STARTTLS。

!!! warning

    请保持以下例外选项处于关闭状态。启用这些选项可能导致密码在网络传输过程中泄露。

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

使用 `db` 时，必须在 `$url_base` 中设置包含协议、主机名和安装路径的完整公共 URL 才能重置密码。否则登录页会隐藏链接，重置请求也会返回登录页。

```php
$url_base = "https://example.org/mrbs";
```

- 使用 `ext` 或 `nw` 时，请用数组传递含空格的参数。字符串会按空白字符拆分，即使加上引号也一样。
- 导出 CSV 时，系统会在以 `=`, `+`, `-`, `@`, `TAB`, `CR` 开头的文本前加上单引号。数值保持不变。
- 请删除 `$clipped`。月视图仍使用 `$clipped_month`。

[外部程序](../authentication/external.md) · [搜索和报告](../user-guide/search-and-reports.md)

## 替换应用程序文件

请将 `web/` 的内容安装到新目录中。覆盖旧目录可能会留下过时的文件。

特别是：

- 从新的`config.inc.php-sample`开始；
- 从旧的`config.inc.php`转移所需的值；
- 故意重新应用自定义主题和常见问题解答内容；和
- 不要用旧副本替换新的默认文件。

## 数据库升级

标准数据库架构仍为版本 82。请勿重新运行安装脚本。

MRBS 在应用程序首次运行时自动升级支持的历史模式。它可能会请求具有更改表权限的数据库凭据。

如果应用程序的常规数据库账户无法更改模式，请使用专用的升级账户。

## 验证

检查密码重置邮件中链接的主机和路径。在两个会话中同时预订同一会议室的同一时段，应当只有一次预订成功。

升级后测试：

- 登录和注销；
- 管理员访问权限；
- 日、周、月视图；
- 创建、编辑和删除；
- 定期预订；
- 批准和注册（如果启用）；
- 搜索、报告和导出；
- 电子邮件发送；和
- 后台或集成路径，例如LDAP、SAML或CMS登录。

检查管理员**帮助**页面以获取预期的MRBS和架构版本。

## 回滚

回滚需要以前的应用程序文件和兼容的数据库备份。仅恢复文件可能会使旧应用程序连接到较新的架构。
