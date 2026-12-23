# LDAP 認証

LDAP 認証は、OpenLDAP や Microsoft Active Directory などの LDAP ディレクトリに対して MRBS ユーザーを検証します。

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

PHP LDAP 拡張機能をインストールする必要があります。

## 接続設定

`config.inc.php` で、ディレクトリ サーバー、プロトコル バージョン、通信のセキュリティ、ベース識別名、および検索フィルターを設定します。変更する前に、関連する LDAP 設定を `systemdefaults.inc.php` からコピーしてください。

LDAP のパスワード認証には、既定で LDAPS または StartTLS が必要です。StartTLS に失敗した場合は必ず接続を拒否します。

- LDAPS · `$ldap_host = 'ldaps://ldap.example.org';`
- StartTLS · `$ldap_host = 'ldap://ldap.example.org';` · `$ldap_tls = true;`

ディレクトリ サーバーの証明書チェーンをインストールして確認します。証明書の問題を回避するために検証を無効にしないでください。

## ユーザー検索

ログイン名は、設定されたユーザー属性とフィルターを使用して特定されます。ディレクトリのレイアウトが異なるため、次のようにテストします。

- 通常のユーザー。
- 管理者。
- 許可された組織単位外のユーザー。
- 無効化されたアカウント。
- 有効な非 ASCII 文字を含むユーザー名 (該当する場合)。

[`ldap_escape()`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/lib/MRBS/Auth/AuthLdap.php)
· `LDAP_ESCAPE_FILTER` / `LDAP_ESCAPE_DN`

## グループと管理者

MRBS は、ディレクトリ属性とグループ メンバーシップを使用してユーザーを識別または説明できます。ネストされたグループの動作がディレクトリと一致していることを確認し、どのグループが MRBS 管理を許可するかを文書化します。

## 属性マッピング

オプションのマッピングでは、電子メール アドレスと表示名を取得できます。

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

属性名と返される形式は、LDAP 実装によって異なります。

## 安全にトラブルシューティングを行う

LDAP デバッグ オプションにより、ディレクトリの詳細が公開される可能性があります。限定されたテストに対してのみ有効にし、出力へのアクセスを制限し、その後すぐに無効にします。

ログインが失敗した場合は、検索フィルターまたは資格情報を変更する前に、通信と証明書を確認してください。