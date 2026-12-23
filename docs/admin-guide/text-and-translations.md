# Text and translations

MRBS separates application vocabulary, site-specific wording, Help pages, and
this MkDocs manual. Choose the correct layer so that upgrades remain manageable.

| Task | Correct location |
| --- | --- |
| Rename a label for one installation | `$vocab_override` in `config.inc.php` |
| Add or improve an MRBS UI language | `web/lang/lang.<language>` |
| Translate or customize the in-application Help page | `web/site_faq/site_faq_<language>.html` |
| Translate this manual | A language-suffixed file below `docs/` |

## Override wording for one site

Do not edit a shipped language file merely to rename “Room” or change the site
title. Find the token in `web/lang/lang.en`, then override it:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

The index order is always language, then token:
`$vocab_override[LANG][TOKEN]`.

Useful site-defined tokens include:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Custom-field tokens are described in [Custom fields](custom-fields.md).
Booking-type descriptions use `type.X`, where `X` is the configured type code.

Overrides survive an upgrade because they live in the site configuration.
Recheck their meaning if a release changes the original token or its context.

## Preserve substitution markers

Language strings can contain `printf` markers such as `%s`, `%d`, or positional
forms such as `%1$d`. Preserve every marker and its type. A translation may
reorder arguments only with the positional form.

Also preserve deliberate HTML fragments, punctuation semantics, and surrounding
spaces. Test strings with counts of zero, one, and many where applicable.

Use MessageFormatter for plurals. Include `other` in every pattern. Without
`intl`, only `one` for 1 and `other` are available.

Booking limits, registration counts and password resets now use MessageFormatter.
In `$vocab_override`, legacy `sprintf` patterns still work but trigger a
deprecation warning when passed named values.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Calendar import messages for new areas, rooms and event counts now use
MessageFormatter. ICU apostrophe syntax also works without `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Select the runtime language

By default, MRBS chooses a language from the browser:

```php
$disable_automatic_language_changing = false;
```

To force one language:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

The token must match an available `web/lang/lang.*` file.
With automatic selection enabled, the locale override takes precedence over
browser preferences. A forced language takes priority over both.

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` must also be supported by the server operating system.
`$cli_language` controls commands run outside the browser. For diagnosis,
`$language_debug = true` writes language and locale information to the error
log; disable it again after troubleshooting.

## Add or maintain an application language

The English file is the reference and fallback. To create a language whose
detected token is `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Then:

1. Keep the PHP opening line and every `$vocab` key.
2. Translate string values, not token names.
3. Save the file as UTF-8.
4. Do not use HTML entities except `&nbsp;`; write UTF-8 characters directly.
5. Preserve substitution markers and intentional markup.
6. Validate the PHP syntax.

```console
php -l web/lang/lang.xx
```

For a missing label, MRBS tries the configured default language before English. A
site override takes precedence.

`$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Check completeness

Remove any old copy of `checklang.php` from the web directory.

Run `check_language.php` on a test copy. Only administrators listed in
`$auth['check_language_users']` can use it.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Select the language and preview the file update with a dry run. Check for
duplicate keys before writing changes. An actual update saves the original as
`lang.xx.old`.

## Translate the in-application Help page

Help text does not come from `$vocab`. It is stored separately:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Select the suffix without an underscore:

```php
$faqfilelang = 'de';
```

Older values such as `'_de'` are accepted for compatibility but deprecated.
The setting is independent of the browser language, so test that the selected
FAQ matches the intended audience. Local edits to shipped FAQ files must be
recorded and reapplied or merged during an upgrade.

## Translate this manual

The documentation website uses suffix files:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

English is the documentation fallback. These files do not affect the MRBS
application UI or its Help page.

## Upgrade-safe workflow

1. Put site-only wording in `$vocab_override`.
2. Keep a list of locally maintained language and FAQ files.
3. Compare a new `lang.en` with the previous version for added or changed tokens.
4. Run `php -l` on every changed language file.
5. Run `check_language.php` on a restricted development instance.
6. Review FAQ changes separately.
7. Test all active languages before deployment.

## Verification checklist

- Browser detection and the forced default select the expected language.
- Missing tokens fall back to understandable English.
- Navigation, forms, errors, approvals, and administration pages render correctly.
- `%s`, `%d`, and positional markers receive the right values.
- Dates, times, weekdays, and time zones use the intended locale.
- Email subjects and bodies, reports, exports, and command-line jobs use the intended language.
- Custom fields, booking types, placeholders, and validation messages are translated.
- The Help page uses the expected `site_faq` file.
- Logs contain no persistent language debugging or sensitive form values.
