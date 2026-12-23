# Choose an authentication method

Authentication answers two separate questions:

1. **Session method:** how MRBS obtains and remembers the user identity.
2. **Authentication method:** how MRBS verifies credentials.

The defaults are PHP sessions and database authentication:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Cookie sessions](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Access levels

MRBS recognizes unknown users, authenticated users, and administrators.
Authentication establishes identity; configuration or the selected backend
determines the access level.

## Available methods in 1.14.2

| Method | Use when |
| --- | --- |
| `db` | MRBS should manage its own users and passwords |
| `db_ext` | Users are stored in another SQL database |
| `ldap` | The organization has LDAP or Active Directory |
| `imap`, `imap_php`, `pop3` | A mail server verifies credentials |
| `cas` | The organization uses a CAS single sign-on service |
| `saml` | A SAML identity provider is available through SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS should use an existing site identity |
| `config` | A small, locally configured user list is sufficient |
| `ext` | A trusted external program performs verification |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | No credential verification is required |

`config` no longer includes sample accounts. Define your own users in
`$auth['user']` in `config.inc.php`.

[POP3](external.md#pop3) USER/PASS now requires an encrypted connection by
default.

!!! warning

    Do not select an authentication method only because it is easy to enable.
    Consider password ownership, account lifecycle, transport security,
    administrator mapping, and recovery procedures.

## Decision guide

- For a standalone installation, start with [database authentication](database.md).
- For a managed organization directory, use [LDAP](ldap.md).
- For established single sign-on, see [external identity providers](external.md).
- Avoid `config` for sizeable or internet-facing installations.
- Use `none` only where booking actions are intentionally unrestricted and
  other controls provide an adequate boundary.

## Test before rollout

Verify successful and unsuccessful login, logout, session expiry, disabled
accounts, administrator mapping, and behavior when the identity provider is
unavailable.

Keep a documented recovery path so an identity-provider configuration error
does not permanently lock every administrator out.
