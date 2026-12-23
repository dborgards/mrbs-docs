# MRBS 1.14.2 リリースノート

[アップグレード中](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Cookie セッション](../operations/upgrading.md#cookie-upgrade) · MRBS は以前の既定値として公開されていた署名鍵を無視し、既定で Cookie セッションをクライアントの IP アドレスに紐付けます。
- Cookie セッションごとに有効期限を保持します。セッションを保存するたびに `variables` テーブルに行が追加される問題も解消しました。
- [Multisite](../operations/multisite.md) · `site` には単一のディレクトリ名を指定します。`.`、`..`、または `/`、`\`、ヌルバイトを含む名前を指定すると、MRBS は HTTP 403 を返します。
- [`$auth['log_credentials']`](../operations/security.md#credentials) · 既定では、エラーログの GET および POST データに含まれるユーザー名、パスワード、パスワードリセット用のキー、レポート用のキーを MRBS がマスクします。

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [URL からカレンダーをインポートする](../operations/upgrading.md#calendar-url) · リダイレクト先の最終的な HTTP または HTTPS の URL を指定します。ホスト名の解決結果はすべてパブリック IP アドレスで、Web サーバーから直接接続できる必要があります。MRBS はリダイレクトをたどりません。
- MRBS は改ざんされたログインリンクによる他サイトへのリダイレクトを防ぐようになりました。
- ユーザー管理者は自分よりアクセスレベルの高いアカウントを編集できません。
- MRBS は予約の詳細をメールで送信する前に、元の予約を編集する権限を確認します。変更がロールバックされると送信待ちの通知を破棄します。
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · カレンダーのインポート時に新しいエリアや部屋、イベント件数を示すメッセージで MessageFormatter を使うようになりました。`intl` がなくても ICU のアポストロフィ構文を利用できます。

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- このバージョンでは、カレンダーのインポート時のメッセージと DataTables の印刷画面で発生する XSS の脆弱性を修正しました。
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- [`config`](../authentication/index.md) のサンプルアカウントは廃止されました。`config.inc.php` の `$auth['user']` に利用者を登録してください。
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- [LDAP](../authentication/ldap.md) のパスワード認証には、既定で LDAPS または StartTLS が必要です。StartTLS に失敗した場合は必ず接続を拒否します。
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) の USER/PASS 認証には、既定で暗号化された接続が必要です。
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- 認証付き [SMTP](../admin-guide/email.md) では既定で TLS が必要です。`$smtp_settings['secure']` が空の場合は STARTTLS を使用します。
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Web ディレクトリに残っている古い `checklang.php` を削除してください。 テスト用のコピーで [`check_language.php`](../admin-guide/text-and-translations.md) を実行します。`$auth['check_language_users']` に登録されている管理者だけが利用できます。
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- 予約制限、登録人数、パスワードのリセットに関するメッセージは MessageFormatter を使うようになりました。`$vocab_override` の従来の `sprintf` 形式も引き続き使えますが、名前付きの値を渡すと非推奨の警告が出ます。
- `$db_login` と `$db_password` は Web ルートの外にあるファイルに保存し、[`config.inc.php`](../admin-guide/config-file.md) から絶対パスで読み込んでください。
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- カレンダーのインポート時に MRBS はファイル名をエスケープしてから表示し、XSS を防ぎます。 [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- データベースのトランザクションにより、同時にリクエストが届いた場合の同一会議室の二重予約を防ぎます。
- 予約種別を変更すると、フォームで最大予約時間が再確認されます。時刻制と時限制の例外は個別に設定します。
- PostgreSQL で会議室名を再び変更できるようになり、エリア編集エラーの特殊文字も正しく表示されます。 [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- `ext` と `nw` で空白を含む引数を渡すには配列を使います。文字列は引用符内でも空白で分割されます。
- `$clipped` は削除してください。月表示では引き続き `$clipped_month` を使います。

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [置換マーカーを保持する](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- `db` でパスワードを再設定するには、`$url_base` にプロトコル、ホスト名、パスを含む完全な公開 URL を設定します。未設定の場合はリンクが非表示になり、再設定を開くとログイン画面に戻ります。 [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV 出力では `=`, `+`, `-`, `@`, `TAB`, `CR` で始まる文字列の先頭にアポストロフィが付きます。数値は変わりません。 [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- 追加情報を要求できるのは予約管理者だけです。一般ユーザーがリマインダーを送信できるのは自分の予約だけです。 [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)