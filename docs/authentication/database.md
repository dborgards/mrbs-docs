# Database authentication

The default `db` method stores users, password hashes, profile fields, and
access levels in the MRBS database.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Initial administrator

On an empty installation, MRBS prompts for the first administrator account.
Afterward, administrators manage users through the web interface.

## User administration

Database authentication supports:

- user creation and deletion;
- administrator access levels;
- password changes and resets;
- profile fields such as display name and email; and
- protection of selected fields from user edits.

The default protected fields are:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

Enable this option to require unique email addresses. Check existing accounts for
duplicates first.

```php
$auth['db']['unique_email'] = true;
```

This option is off by default. Address comparisons ignore case. For Gmail, dots in
the local part are ignored and gmail.com and googlemail.com are treated as
equivalent. When multiple accounts share an address, resetting a password cannot
give them the same password.

## Password reset

With `db`, password reset requires the full public URL in `$url_base`, including
scheme, host and installation path. Otherwise the login form hides the link and
reset requests return to login.

```php
$url_base = "https://example.org/mrbs";
```

Password reset depends on a valid user email address and correctly configured
outgoing mail. The reset key has a limited lifetime:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Test the entire reset flow before relying on it for account recovery.

Check that the reset URL points to the public site even behind a proxy. Never copy
a request header into the configuration. Test the link while signed out.

## User deletion

MRBS can prevent deletion of users referenced by bookings:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

This can preserve attribution and reporting integrity. Decide whether your
retention and privacy policy favors preserving the account record or removing
personal data.

## Operational guidance

- Give each person an individual account.
- Do not share administrator credentials.
- Protect mail delivery used for password reset.
- Review administrator accounts regularly.
- Back up the database because it contains the complete identity store.
