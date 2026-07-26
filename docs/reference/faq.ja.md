# よくある質問

この FAQ には、オープンおよびクローズ済みの MRBS サポート問題からの繰り返しの質問が凝縮されています。回答は MRBS 1.12.2 と照合されています。古い回避策は、単に問題に一度登場したという理由だけで含まれるわけではありません。

## この FAQ が選ばれた経緯

このレビューでは、次のラベルの少なくとも 1 つが含まれる問題が取り上げられました: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, そして`custom view help`。

2026 年 7 月 26 日、`support request` ラベルだけで 3,076 件の発行が含まれており、そのうち 1,590 件がオープン、1,486 件がクローズされました。多くは、インポートされた過去のケース、1 回限りのカスタマイズ、機能リクエスト、または確認済みの回答のない質問です。繰り返し発生する質問とその回答が 1.12.2 でも役立つものだけを以下に示します。問題のリンクは出所を提供するものであり、現在の構成リファレンスを置き換えるものではありません。

## 設置と診断

### 空白のページまたは HTTP 500 が表示されるのはなぜですか?

まず、Web サーバーと PHP エラー ログを読んでください。空白のページは目に見える症状にすぎません。有用なエラーは通常、ログに記録されます。次に、次のことを確認します。

1. サポートされているPHP バージョンと必要な拡張子。
2. `config.inc.php` と `php -l config.inc.php`;
3. データベース接続と一致する PDO ドライバー。
4. ファイル権限とアクティブな PHP 構成。そして
5. 失敗したリクエストが意図した MRBS インストールに到達したかどうか。

運用システム上でパブリック PHP エラー表示を有効にしたり、問題に資格情報を貼り付けたりしないでください。 [トラブルシューティング](../operations/troubleshooting.md) を参照してください。元の [サポートケース #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) には製品固有の修正が確認されていなかったため、この回答はローカル ログからの証拠から始まります。

### cPanel または共有ホスティングでデータベースへのログインが失敗するのはなぜですか?

ホスティング コントロール パネルによって作成された正確なデータベースとユーザー名を使用します。 cPanel では、両方の接頭辞としてホスティング アカウント名が付けられることがよくあります。また、ユーザーがそのデータベースに対する権限を持っていることも確認してください。 `SQLSTATE[28000]` または「ユーザーのアクセスが拒否されました」は、MRBS テーブル エラーではなく、データベース認証または許可エラーです。

`$db_database`、`$db_login`、`$db_password` をコントロール パネルの値と一致させてください。接続が成功した後にのみスキーマを作成してください。 [問題 #3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) および [インストール](../getting-started/installation.md) を参照してください。

### 構成を変更しても効果がないのはなぜですか?

この展開およびサイトによってロードされた `config.inc.php` を編集したことを確認してください。後で割り当てられた値は、以前の値をオーバーライドします。既存のエリアに保存された設定はデータベースに保存されます。 `areadefaults.inc.php` を変更すると、新しいエリアのデフォルトのみが変更されます。マルチサイト モードでは、選択したサイトとその構成を確認します。最後に、該当する場合、PHP オペコード キャッシュをクリアまたは再起動します。

[config.inc.phpの詳細](../admin-guide/config-file.md) および [トラブルシューティング](../operations/troubleshooting.md) を参照してください。

## ログインしてLDAP

### カレンダーを表示する前にユーザーにサインインを要求するにはどうすればよいですか?

設定:

```php
$auth['deny_public_access'] = true;
```

サインアウトしたビューをプライベート ブラウザ ウィンドウでテストします。この設定により、公開カレンダーへのアクセスがブロックされます。認証バックエンドの選択や構成は行いません。 [問題 #3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) および [ユーザーと権限](../admin-guide/users-and-permissions.md) を参照してください。

### MRBS が PHP LDAP 拡張子が欠落していると言っているのはなぜですか?

Web サーバーで使用される PHP ランタイムの LDAP 拡張機能をインストールまたは有効にします, その後、そのランタイムを再起動します。コマンドライン PHP と Web サーバー PHP は、異なる `php.ini` ファイルをロードできます, したがって、`php -m` のみに依存するのではなく、Web ランタイムを確認してください。正確なパッケージ名と再起動コマンドは、オペレーティング システムと PHP のインストールによって異なります。

[問題 #1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) および [LDAP 認証](../authentication/ldap.md) を参照してください。

### 正しい LDAP ベース DN とユーザー DN を見つけるにはどうすればよいですか?

組織名からディレクトリ ツリーを推測しないでください。 MRBS が使用する同じサーバー、TLS モード、ベース DN、検索 ID、およびユーザー名属性を使用して、`ldapsearch` などのLDAP クライアントでクエリを実行します。 Active Directory は通常、`sAMAccountName` を使用します。 OpenLDAP は一般的に `uid` を使用しますが、ディレクトリ スキーマには権限があります。

エンドユーザーのバインドとは別に検索 ID をテストし、バインド パスワードを公開しないでください。 [問題 #1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083) の根本原因は、間違った DN でした。

### LDAP アクセスをグループに制限するにはどうすればよいですか?

`$ldap_filter` を使用して、ユーザーが MRBS にアクセスできるディレクトリを決定します。メンバーシップがユーザー オブジェクトに保存されている Active Directory レイアウトの場合、フィルターは `memberof` に一致します。メンバーシップがグループ オブジェクトに保存される OpenLDAP スタイルのレイアウトの場合、`$ldap_filter_base_dn`、`$ldap_filter_user_attr`、および適切な `$ldap_filter` を設定します。

ディレクトリの正確な DN と属性名を使用し、許可されたアカウントと拒否されたアカウントをテストし、ネストされたグループがどのように動作するかを確認します。これらのアクセス フィルターは、MRBS 管理者を識別する `$ldap_admin_group_dn` とは別のものです。 [問題 #2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) および [LDAP 認証](../authentication/ldap.md) を参照してください。

### LDAP ログインは機能します。ユーザーが MRBS 管理者ではないのはなぜですか?

`$ldap_admin_group_dn` が設定されている場合、MRBS は `$auth['admin']` の代わりにそのグループを使用します。確認する：

- 完全なグループ DN。
- デフォルトでは `$ldap_group_member_attrib` — `memberof`。
- LDAP 検索 ID がユーザーのメンバーシップ属性を読み取る可能性があること。そして
- ディレクトリが直接のメンバーシップを返すか、ネストされたメンバーシップを返すか。

保護されたテスト環境でのみ LDAP 診断を一時的に有効にし、その後削除します。 [問題 #3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943) では、検索 ID は最初に必要なグループ情報を読み取ることができませんでした。

### パスワード バインドは機能するのに、MRBS アップグレード後に LDAP が失敗するのはなぜですか?

現在の MRBS では、ユーザーの DN と、表示名や電子メールなどの属性を検索する必要がある場合があります。匿名検索が利用できない場合は、次のように設定します。

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

検索 ID には、必要な読み取りアクセス許可のみを与えます。パスワードはドキュメント ルートの外に保持し、保護された構成ファイルから含めてください。 [問題 #3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895) を参照してください。

### MRBS は複数の LDAP ディレクトリを検索できますか?

はい。 `$ldap_host`、`$ldap_port`、`$ldap_base_dn` などの多くの LDAP 設定と検索属性は配列にすることができます。 1 つの配列対応 LDAP パラメーターが配列の場合、すべての配列対応パラメーターは同じ数の要素 (ディレクトリごとに 1 つ) を持つ必要があります。

各ディレクトリのログイン、属性検索、アクセス フィルタ、および管理者のマッピングをテストします。 [問題 #3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) および`systemdefaults.inc.php` の LDAP セクションを参照してください。

## 予約、部屋、許可

### カスタム予約フィールドが 1 つの予約では機能するのに、一連の予約では機能しないのはなぜですか?

すべてのカスタム予約列は、同じ名前、型、長さ、NULL 可能性、およびデフォルトで、`entry` テーブルと `repeat` テーブルの両方に存在する必要があります。両方の列を 1 つのスキーマ変更として扱います。

[問題 #3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) および [カスタムフィールド](../admin-guide/custom-fields.md) を参照してください。

### 部屋のキャパシティーにより、参加者が多すぎると予約ができなくなりますか?

いいえ。部屋 `capacity` の値は、MRBS によって表示される部屋のメタデータです。予約の参加者数と自動的に比較されることはありません。サイトでこのルールを強制する必要がある場合は、同一の参加者数カスタム フィールドを `entry` と `repeat` に追加し、サーバー側検証を実装して維持します。クライアント側の検証だけでは不十分です。

登録が有効な場合、そのイベント容量によってそのイベントの登録が制御されます。適切なサイズの部屋が自動的に選択されるわけではありません。 [問題 #1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055)、[エリアと部屋](../admin-guide/areas-and-rooms.md)、および [カスタムフィールド](../admin-guide/custom-fields.md) を参照してください。

### 1つのエリアで午前中は30分枠、その後は15分枠を利用できますか?

標準エリア設定ではありません。エリアには 1 回の解像度があります。一日中必要な最小解像度を使用するか、リソースと運用モデルが許可する場合は別のエリアを作成します。時間依存の解決には、コードのカスタマイズを維持する必要があります。

[問題 #4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011) を参照してください。

### 予約作成者に「編集」または「削除」が表示されないのはなぜですか?

**Rooms** を通じて既存エリアの予約ポリシーをご確認ください。事前/将来の編集制限や過去の予約のルールにより、作成者からもこれらのアクションが削除される可能性があります。また、サインインしている ID、所有権、管理者ステータス、およびアイテムが 1 回だけのものであるか、連続しているものであるかを確認します。

`areadefaults.inc.php` を変更しても、既存のエリアは更新されません。 [問題 #3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) および [予約ポリシー](../admin-guide/booking-policies.md) を参照してください。

### マルチルーム予約で選択された部屋は永続的にリンクされますか?

No. MRBS は個別の予約エントリを作成します。 1 つが後で編集または削除された場合、他のグループは永続的なリンク グループではなくなります。サイトが作成、編集、および削除操作を通じてそのリストを維持している場合を除き、選択したすべてのルームの生成されたリストをすべての説明にコピーしないでください。

[問題 #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) を参照してください。

### さらにアクセス レベルを追加したり、カスタム ロールにレポート アクセスのみを付与したりできますか?

標準 MRBS は、アクセス レベル 0、1、および 2 を使用します。追加の数値ロールとページ固有の権限には、アップグレードのたびにローカル認証のカスタマイズ、テスト、レビューが必要です。古い問題からのパッチはサポートされている構成オプションではありません。

要件を満たす場合は、標準的なエリア/部屋の委任と、狭い許可リストを使用したパブリック レポートを優先します。 [問題 #3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) および [ユーザーと権限](../admin-guide/users-and-permissions.md) を参照してください。

## メール、言語、時間

### 電子メールのデバッグで「受信者がいません」と報告されるのはなぜですか?

少なくとも 1 つの対象受信者の役割を有効にします。

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

最初のオプションには、`$mail_settings['recipients']` を設定します。エリアおよびルームの管理者は、電子メール アドレスを MRBS に保持してください。 LDAP ユーザーは、予約者に通知されるときに、読みやすく正しくマッピングされた電子メール属性を必要とします。次に、イベントの作成、編集、削除を個別にテストします。

[問題 #3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) および [電子メール通知](../admin-guide/email.md) を参照してください。

### `$override_locale` にはどの値を使用すればよいですか?

オペレーティング システムのロケール文字列ではなく、`en`、`en-GB`、`de`、`fr`、`es` などの BCP 47 言語タグを使用します。サーバーには適切なロケール データがまだ必要です。 Unix 系システムでは、`locale -a` はインストールされているロケールを示します。

MRBS 自動選択を使用するには、`$override_locale` を空のままにしておきます。 [問題 #3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) および [テキストと翻訳](../admin-guide/text-and-translations.md) を参照してください。

### 表示時間がちょうど 1 時間間違っているのはなぜですか?

順番に確認してください:

1. 部屋とエリアのタイムゾーン。
2. グローバル `$timezone`;
3. PHP のタイムゾーンとタイムゾーンデータパッケージ。
4. 影響を受ける日付の夏時間への移行。そして
5. 保存されているタイムスタンプが間違っているのか、その表示だけが間違っているのか。

固定 UTC オフセットではなく、`Europe/Berlin` などの IANA タイムゾーンを使用します。古い問題には、バージョン固有の書式設定の回避策が記載されています。 `$force_strftime` は MRBS 1.12.2 の設定ではないため、[問題 #3967](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967) からコピーしてはなりません。 [トラブルシューティング](../operations/troubleshooting.md) を参照してください。

### ヘルプ ページとインターフェイス テキストをカスタマイズまたは翻訳するにはどうすればよいですか?

アプリケーション内のヘルプ ページは、`web/site_faq/` からロードされます。たとえば、スペイン語では `site_faq_es.html` が使用されます。言語を明示的に選択する必要がある場合は、`$faqfilelang = 'es'` を設定します。サポートされている言語ごとに完全に翻訳されたファイルを保存します。

インターフェースを簡単に変更する場合は、`web/lang/lang.*` を編集する代わりに、`config.inc.php` で `$vocab_override[LANG][TOKEN]` を使用します。カスタム データベース フィールドは、`entry.catering` などのトークンを使用します。

[問題 #2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) および [テキストと翻訳](../admin-guide/text-and-translations.md) を参照してください。

## レポート、マルチサイト、カスタマイズ

### スケジュールされたジョブでレポートまたは iCalendar データをエクスポートするにはどうすればよいですか?

未認証の GET レポートはデフォルトで無効になっています。この方法で情報が公開される可能性がある場合は、意図的に有効にし、次のように制限してください。

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

推測不可能なキー、狭いエリア/部屋の許可リスト、HTTPS、および保護されたスケジューラを使用します。サインアウト中に正確な出力をテストします。レポート URL は事実上認証情報であり、ログや履歴を通じて漏洩する可能性があります。

[問題 #3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) および [検索とレポート](../user-guide/search-and-reports.md) を参照してください。

### 複数の MRBS サイトが 1 セットのテーブルを共有できますか?

いいえ、予約と設定を別々にする必要がある場合はその限りではありません。各サイトには、別個のデータベース内に、または共有データベース内に一意の `$db_tbl_prefix` を持つ独自の MRBS テーブルが必要です。コードは共有できますが、テーブル セットは重複してはなりません。

MRBS スキーマ スクリプトを使用してすべてのサイトのテーブルを作成し、そのプレフィックスを一貫して適用します。 [問題 #3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) および [マルチサイト](../operations/multisite.md) を参照してください。

### 要求されたすべてのビューまたはテーマは構成を通じて利用可能ですか?

いいえ。特定のカレンダー レイアウトへの追加のルーム テキストの挿入、独立した予約のリンク、アクセス レベルの追加、テーマ アーキテクチャの置き換えなどのリクエストには、コードの変更が必要になる場合があります。サポートの問題からパッチを適用する前に、次のことを行ってください。

- 1.12.2 に設定または拡張ポイントがすでに存在するかどうかを確認します。
- 変更は生成されたファイルとベンダー ファイルの外に保持します。
- 作成、編集、削除、プライバシー、権限のテストを追加します。そして
- 次回のアップグレードに備えてカスタマイズを記録します。

例には、[カスタムビューの問題 #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) や [テーマリクエスト #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22) などがあります。