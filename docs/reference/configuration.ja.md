# 構成リファレンス

このページでは、一般的なタスクを MRBS 1.12.2 の関連設定グループにマッピングします。正式なデフォルトと詳細なコメントは、1.12.2 リリースの `web/systemdefaults.inc.php` および `web/areadefaults.inc.php` に残ります。

## コア設定

| タスク | 設定 |
| --- | --- |
| インストールのタイムゾーンを設定する | `$timezone` |
| MySQL または PostgreSQL を選択してください | `$dbsys` |
| データベースアクセスを構成する | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| テーブルの接頭辞を変更する | `$db_tbl_prefix` |
| ベース URL の動作を設定する | `$url_base` および関連する URL 設定 |
| マルチサイトを有効にする | `$multisite` |

## カレンダーとディスプレイ

| タスク | 設定 |
| --- | --- |
| デフォルトのビュー | `$default_view` |
| 週の始まり | `$weekstarts` |
| 平日勤務 | `$weekdays` |
| ミニカレンダー | `$display_mincals` |
| タイムライン | `$show_timeline` |
| 日付と時刻の形式 | `$datetime_formats` |
| キオスクモード | `$kiosk_mode_enabled` |

## 認証とアクセス

| タスク | 設定 |
| --- | --- |
| 認証の選択 | `$auth["type"]` |
| セッション方法の選択 | `$auth["session"]` |
| サインアウトしたアクセスを拒否する | `$auth['deny_public_access']` |
| 予約を管理者に制限する | `$auth['only_admin_can_book']` |
| 管理者にポリシーに従うよう要求する | `$auth['admin_must_obey_policies']` |
| LDAP を設定します | `$ldap_*` 設定 |
| SAML を設定します | `$auth['saml']` 設定 |

## 電子メール

| タスク | 設定 |
| --- | --- |
| バックエンドの選択 | `$mail_settings['admin_backend']` |
| 送信者 | `$mail_settings['from']` |
| デフォルトの受信者 | `$mail_settings['recipients']` |
| イベントの予約 | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP接続 | `$smtp_settings` |
| iCalendarを添付する | `$mail_settings['icalendar']` |

## レポートとエクスポート

| タスク | 設定 |
| --- | --- |
| デフォルトのレポート範囲 | `$default_report_days` |
| CSV 区切り文字とエンコーディング | `$csv_*` 設定 |
| 公開レポートキー | `$report_keys_enabled`, `$report_keys` |
| 公共エリア/部屋の許可リスト | `$report_open_areas`, `$report_open_rooms` |

## エリアのデフォルト

`web/areadefaults.inc.php` には、次の新しい領域のデフォルトが含まれています。

- 時間または期間モード。
- 解決策と営業時間。
- 事前および期間の制限。
- 使用制限。
- プライバシー;
- 承認、リマインド、確認。
- 登録;そして
- 予約タイプ。

Web インターフェイスを介して既存のエリアを設定します。
