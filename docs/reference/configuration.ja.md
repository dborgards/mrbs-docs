# 設定リファレンス

このページでは、一般的なタスクを MRBS 1.14.2 の関連設定グループにマッピングします。正式なデフォルトと詳細なコメントは、1.14.2 リリースの `web/systemdefaults.inc.php` および `web/areadefaults.inc.php` に残ります。

## コア設定

| タスク | 設定 |
| --- | --- |
| インストールのタイムゾーンを設定する | `$timezone` |
| MySQL または PostgreSQL を選択してください | `$dbsys` |
| データベースアクセスを設定する | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| テーブルの接頭辞を変更する | `$db_tbl_prefix` |
| ベース URL の動作を設定する | `$url_base` および関連する URL 設定 |
| マルチサイトを有効にする | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[パスワードのリセット](../authentication/database.md)

`db` でパスワードを再設定するには、`$url_base` にプロトコル、ホスト名、パスを含む完全な公開 URL を設定します。未設定の場合はリンクが非表示になり、再設定を開くとログイン画面に戻ります。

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
| ICU / `strftime` | `$force_strftime = false` |

`$clipped` は削除してください。月表示では引き続き `$clipped_month` を使います。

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
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · パスワードのリセット | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

24 時間経過後の最初のリクエストでプロファイルを更新します。間隔を 0 にすると無効になります。PHP 内蔵ハンドラーでは MRBS によるセッション暗号化は行われません。

## 電子メール

| タスク | 設定 |
| --- | --- |
| 送信方式の選択 | `$mail_settings['admin_backend']` |
| 送信者 | `$mail_settings['from']` |
| デフォルトの受信者 | `$mail_settings['recipients']` |
| イベントの予約 | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP接続 | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| iCalendarを添付する | `$mail_settings['icalendar']` |

## レポートとエクスポート

| タスク | 設定 |
| --- | --- |
| デフォルトのレポート範囲 | `$default_report_days` |
| CSV 区切り文字とエンコーディング | `$csv_*` 設定 |
| 公開レポートキー | `$report_keys_enabled`, `$report_keys` |
| 公共エリア/部屋の許可リスト | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## エリアのデフォルト

`web/areadefaults.inc.php` には、新規エリア向けの次のデフォルト値が含まれています。

- 時間または期間モード。
- 解決策と営業時間。
- 事前および期間の制限。
- 使用制限。
- プライバシー。
- 承認、リマインド、確認。
- 登録。
- 予約タイプ。

Web インターフェイスを介して既存のエリアを設定します。

[予約ポリシー](../admin-guide/booking-policies.md) · `$exempt_types`
