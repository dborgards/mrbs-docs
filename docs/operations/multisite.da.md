# Flere websteder

Tilstanden med flere websteder lader én installation af MRBS-koden betjene flere logisk adskilte websteder.

```php
$multisite = true;
```

Hvert websted har en konfigurationsmappe:

```text
sites/
└── example/
    └── config.inc.php
```

Webstedet vælges med en parameter i URL'en:

```text
https://rooms.example.org/?site=example
```

Angiv ét mappenavn i `site`. MRBS svarer med HTTP 403 ved `.`, `..` eller navne med `/`, `\` eller en nulbyte.

## Isolationsmodel

Hvert websted skal minimum bruge sit eget tabelpræfiks:

```php
$db_tbl_prefix = 'example_';
```

Webstedets konfiguration kan også ændre tema, autentificering, mail og andre indstillinger.

!!! warning

    Flere websteder deler applikationskode; det giver ikke stærk isolation mellem installationerne. En konfigurationsfejl eller sårbarhed i applikationen kan påvirke mere end ét websted. Brug separate installationer, hvis der kræves stærkere isolation.

## Operationelle overvejelser

- Sikkerhedskopier hvert websteds tabeller og konfiguration.
- Anvend opgraderinger på alle websteder sammen, fordi de deler kode.
- Test autentificeringen separat for hvert websted.
- Sørg for, at genererede links bevarer webstedsvalget.
- Bekræft kiosktilstand og offentlige rapporter i hver webstedskontekst.
- Dokumentér tabelpræfikserne for at undgå utilsigtet vedligeholdelse på tværs af websteder.

MRBS 1.14.2-integrationen understøtter ikke autentificering via WordPress Multisite.

[Nulstilling af adgangskode](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
