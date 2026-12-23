# External identity providers

MRBS 1.14.2 can integrate with several existing identity systems. Prefer the
method already operated and supported by your organization.

## CAS

Configure the CAS host, port, and context, and provide a trusted CA certificate
path.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Keep server validation enabled in production.

## SAML

SAML support uses an existing SimpleSAMLphp installation. Configure its
absolute path, authentication source, and attribute mapping:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Map an immutable, unique identity to the MRBS username. Test attribute absence
and changes as well as the successful path.

## WordPress and Joomla

These methods load the surrounding CMS and reuse its accounts and roles.
Configure the relative installation path and explicitly map user and
administrator roles.

Upgrades to the CMS can affect integration behavior. Test MRBS login after each
CMS upgrade.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

Wix integration uses a site API key and badge or profile information. Keep API
credentials out of the repository and use the narrowest available permissions.

## External database

`db_ext` reads users from a separate SQL database. Configure a dedicated
read-only database account where possible and select the correct password
format.

## External program

The `ext` method passes authentication work to a configured executable. Treat
the program and every argument as security-sensitive. Avoid shell
interpolation, restrict filesystem permissions, and never log passwords.

For `ext` and `nw`, use an array for arguments containing spaces. Strings are
split on whitespace and shell quoting has no effect.

The examples use placeholder executables. Supply the absolute path and arguments
required by your own program. An exit status of zero means success. The NetWare
method appends the username itself and sends the password on standard input.

**`ext`**

```php
$auth['type'] = 'ext';
$auth['prog'] = '/usr/local/bin/check-user';
$auth['params'] = ['/etc/room service/users', '#USERNAME#', '#PASSWORD#'];
```

**`nw`** · `-S … -U username` · STDIN (`password`)

```php
$auth['type'] = 'nw';
$auth['prog'] = '/usr/local/bin/check-netware';
$auth['params'] = ['Server A'];
```

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## POP3

POP3 USER/PASS now requires an encrypted connection by default.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Rollout checklist

- Verify identity-provider TLS.
- Map administrators explicitly.
- Test logout and session expiry.
- Test disabled and removed users.
- Define behavior during provider downtime.
- Keep a recovery procedure for configuration mistakes.
