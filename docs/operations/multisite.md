# Multisite

Multisite mode lets one MRBS code installation serve several logically
separate sites.

```php
$multisite = true;
```

Each site has a configuration directory:

```text
sites/
└── example/
    └── config.inc.php
```

Sites are selected using the query string:

```text
https://rooms.example.org/?site=example
```

Use a single directory name for `site`. MRBS returns HTTP 403 for `.`, `..` or
names containing `/`, `\` or a null byte.

## Isolation model

Each site should use its own table prefix at minimum:

```php
$db_tbl_prefix = 'example_';
```

Site configuration can also override theme, authentication, mail, and other
settings.

!!! warning

    Multisite is shared application code, not strong tenant isolation. A
    configuration error or application vulnerability can affect more than one
    site. Use separate deployments where stronger isolation is required.

## Operational considerations

- Back up every site's tables and configuration.
- Apply upgrades to all sites together because they share code.
- Test authentication separately for each site.
- Ensure generated links retain the site selection.
- Verify kiosk mode and public reports in each site context.
- Document table prefixes to avoid accidental cross-site maintenance.

WordPress multisite authentication is not supported by the MRBS 1.14.2
integration.

[Password reset](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
