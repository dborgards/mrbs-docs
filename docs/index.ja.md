---
hide:
  - navigation
  - toc
---

# 紙の痕跡のない会議室

MRBS は、会議室やその他の共有リソースを予約するための無料の Web ベースのアプリケーションです。このマニュアルは、**MRBS 1.12.2** を対象としています。

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **インストールMRBS**

    ---

    PHPとデータベースを準備し、アプリケーションをインストールして初期設定を完了します。

    [:octicons-arrow-right-24: 始めましょう](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **カレンダーを使用**

    ---

    部屋を検索し、予約を作成し、定期的な会議を管理します。

    [:octicons-arrow-right-24: ユーザーガイド](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **インストールを実行**

    ---

    エリア、部屋、ユーザー、認証、電子メール、予約ポリシーを構成します。

    [:octicons-arrow-right-24: 管理者ガイド](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **安全に操作してください**

    ---

    アップグレードを計画し、展開を保護し、問題のトラブルシューティングを行い、データベースを保守します。

    [:octicons-arrow-right-24: 操作ガイド](operations/security.md)

</div>

## 自分の道を選択してください

=== 「新規設置」

    1. [要件](getting-started/requirements.md)をご確認ください。
    2. [インストールガイド](getting-started/installation.md) をフォローしてください。
    3. [最初のセットアップ](getting-started/first-setup.md) を完了します。

=== 「既存のインストール」

    1. [アップグレードガイド](operations/upgrading.md) をお読みください。
    2. データベースと構成の両方をバックアップします。
    3. [1.12.2 リリースノート](reference/release-notes.md) を確認してください。

=== 「何か設定が必要です」

    [構成の概要](admin-guide/configuration.md) から始めて、次に [構成リファレンス](reference/configuration.md) を使用して関連する設定を見つけます。

!!! info 「リリース固有のドキュメント」

    このマニュアルでは、MRBS 1.12.2 について説明します。開発ブランチまたは古いリリースでは設定と動作が異なる場合があります。

## MRBS が提供するもの

- 日、週、月、年のカレンダー ビュー
- 柔軟な定期予約
- 競合防止と設定可能な予約ポリシー
- MySQL および PostgreSQL をサポート
- 複数の認証バックエンドとアクセス レベル
- 電子メール通知、レポート、カレンダーのエクスポート
- 複数の言語とエリアごとの構成

MRBS は GNU 一般公衆利用許諾書に基づいて配布されています。ソース コード、ダウンロード、問題追跡は、[GitHub の MRBS プロジェクト](https://github.com/meeting-room-booking-system/mrbs-code) から入手できます。