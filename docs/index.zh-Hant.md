---
hide:
  - navigation
  - toc
---

# 無紙化預訂會議室

MRBS 是一款免費的 Web 應用程式，用於預訂會議室和其他共享資源。本手冊介紹 **MRBS 1.12.2**。

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle }**安裝MRBS**

    ---

    準備PHP和資料庫，安裝應用程式，並完成初始設定。

    [:octicons-arrow-right-24: 開始使用](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle }**使用日曆**

    ---

    尋找會議室／設備、建立預訂並管理定期會議。

    [:octicons-arrow-right-24: 使用者指南](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle }**運行安裝**

    ---

    設定區域、會議室／設備、使用者、身分驗證、電子郵件和預訂策略。

    [:octicons-arrow-right-24: 管理員指南](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle }**安全操作**

    ---

    規劃升級、保護部署、解決問題並維護資料庫。

    [:octicons-arrow-right-24: 操作指南](operations/security.md)

</div>

## 選擇適合您的路徑

=== “新安裝”

    1. 檢查[系統需求](getting-started/requirements.md)。
    2. 按照[安裝指南](getting-started/installation.md)操作。
    3. 完成[初始設定](getting-started/first-setup.md)。

=== “現有安裝”

    1. 閱讀[升級指南](operations/upgrading.md)。
    2. 備份資料庫和設定。
    3. 查看[1.12.2 發行說明](reference/release-notes.md)。

=== “需要設定一些東西”

    從[設定概覽](admin-guide/configuration.md)開始，然後使用[設定參考](reference/configuration.md)找到相關設定。

!!! info “特定於發佈的文件”

    本手冊介紹MRBS 1.12.2。開發分支或舊版本中的設定和行為可能有所不同。

## MRBS提供什麼

- 日、週、月和年日曆視圖
- 靈活的定期預訂
- 衝突預防和可設定的預訂政策
- MySQL和PostgreSQL支持
- 多種身分驗證方法和存取等級
- 電子郵件通知、報告和日曆匯出
- 多種語言和按區域設定

MRBS 根據 GNU 通用公共授權分發。原始碼、下載和問題追蹤可從 [MRBS GitHub 上的項目](https://github.com/meeting-room-booking-system/mrbs-code) 取得。
