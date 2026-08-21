---
hide:
  - navigation
  - toc
---

# 无纸化预订会议室

MRBS 是一款免费的 Web 应用程序，用于预订会议室和其他共享资源。本手册介绍 **MRBS 1.12.2**。

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle }**安装MRBS**

    ---

    准备PHP和数据库，安装应用程序，并完成初始设置。

    [:octicons-arrow-right-24: 开始使用](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle }**使用日历**

    ---

    查找房间、创建预订并管理定期会议。

    [:octicons-arrow-right-24: 用户指南](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle }**运行安装**

    ---

    配置区域、房间、用户、身份验证、电子邮件和预订策略。

    [:octicons-arrow-right-24: 管理员指南](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle }**安全操作**

    ---

    规划升级、保护部署、解决问题并维护数据库。

    [:octicons-arrow-right-24: 操作指南](operations/security.md)

</div>

## 选择适合您的路径

=== “新安装”

    1. 检查[系统要求](getting-started/requirements.md)。
    2. 按照[安装指南](getting-started/installation.md)操作。
    3. 完成[初始设置](getting-started/first-setup.md)。

=== “现有安装”

    1. 阅读[升级指南](operations/upgrading.md)。
    2. 备份数据库和配置。
    3. 查看[1.12.2 发行说明](reference/release-notes.md)。

=== “需要配置一些东西”

    从[配置概览](admin-guide/configuration.md)开始，然后使用[配置参考](reference/configuration.md)找到相关设置。

!!! info “特定于发布的文档”

    本手册介绍MRBS 1.12.2。开发分支或旧版本中的设置和行为可能有所不同。

## MRBS提供什么

- 日、周、月和年日历视图
- 灵活的定期预订
- 冲突预防和可配置的预订政策
- MySQL和PostgreSQL支持
- 多种身份验证方法和访问级别
- 电子邮件通知、报告和日历导出
- 多种语言和按区域配置

MRBS 根据 GNU 通用公共许可证分发。源代码、下载和问题跟踪可从 [MRBS GitHub 上的项目](https://github.com/meeting-room-booking-system/mrbs-code) 获取。
