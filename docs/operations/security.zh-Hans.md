# 安全性

系统安全取决于 Web 服务器、PHP、数据库、MRBS 配置以及所选的身份提供商。

## 保持软件最新

- **1.14.2** · MRBS 会忽略以前公开的默认签名密钥，并默认将 Cookie 会话绑定到客户端 IP 地址。
- **1.14.1** · MRBS 会阻止通过特制的登录链接重定向到其他网站。
- **1.14.0** · 此版本修复了日历导入消息和 DataTables 打印视图中的 XSS 漏洞。
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    请从网站目录中删除所有旧版 `checklang.php` 文件。
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 发行说明](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

将PHP、数据库、Web 服务器和操作系统保持在受支持的供应商生命周期内。

## 保护配置和传输

- 服务MRBS超过HTTPS。
- 限制对`config.inc.php`的访问。
- 将数据库、SMTP、LDAP 和 API 凭证置于源代码控制之外。
- 验证 TLS 对等点和主机名。
- 疑似暴露后轮换凭证。

## 数据库权限

为应用程序使用专用数据库账户，并且只授予必需的权限。在运维条件允许时，升级期间的模式变更应使用单独账户。

备份包含预订和用户数据，需要与生产数据库相同的保护。

## 公共访问

明确检查注销行为：

- 预订详情可见性；
- 私人预订；
- 搜索和公开报告；
- 信息亭模式；
- 日历导出；和
- 注册名称。

当所有访问都需要会话时，请使用`$auth['deny_public_access']`。

## 安装文件

不要通过 Web 服务器公开测试实用程序、SQL 脚本、备份、日志或配置副本。 `testdata.php` 等文件用于测试，不得公开访问。

## 记录

记录没有凭据或私人预订内容的操作错误。凭证日志记录默认处于禁用状态，并且应保持禁用状态：
{: #credentials }

```php
$auth['log_credentials'] = false;
```

默认情况下，MRBS 会在错误日志中遮蔽 GET 和 POST 数据中的用户名、密码、密码重置密钥和报表密钥。

## 例行审查

定期回顾：

- 管理员帐户；
- 区域和房间管理员联系人；
- 公开报告密钥；
- 身份提供者的秘密；
- 备份恢复；
- 依赖项和版本更新；和
- Web 和应用程序日志以防止意外访问。
