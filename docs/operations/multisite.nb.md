# Multisite

Multisite-modus gjør at én installasjon av MRBS-koden kan betjene flere logisk adskilte nettsteder.

```php
$multisite = true;
```

Hvert nettsted har en konfigurasjonskatalog:

```text
sites/
└── example/
    └── config.inc.php
```

Nettsteder velges ved hjelp av søkestrengen:

```text
https://rooms.example.org/?site=example
```

Oppgi ett mappenavn i `site`. MRBS svarer med HTTP 403 ved `.`, `..` eller navn med `/`, `\` eller en nullbyte.

## Isolasjonsmodell

Hvert nettsted bør minimum bruke sitt eget tabellprefiks:

```php
$db_tbl_prefix = 'example_';
```

Nettstedkonfigurasjon kan også overstyre tema, autentisering, e-post og andre innstillinger.

!!! warning

    Multisite er delt applikasjonskode, ikke sterk leietakerisolasjon. En konfigurasjonsfeil eller applikasjonssårbarhet kan påvirke mer enn ett nettsted. Bruk separate distribusjoner der sterkere isolasjon er nødvendig.

## Operasjonelle hensyn

- Sikkerhetskopier alle nettsteds tabeller og konfigurasjon.
- Bruk oppgraderinger på alle nettsteder sammen fordi de deler kode.
- Test autentisering separat for hvert nettsted.
- Sørg for at genererte lenker beholder nettstedutvalget.
- Bekreft kioskmodus og offentlige rapporter i hver nettstedskontekst.
- Dokumenttabellprefikser for å unngå utilsiktet vedlikehold på tvers av nettsteder.

WordPress multisite-autentisering støttes ikke av MRBS 1.14.2-integrasjonen.

[Tilbakestill passord](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
