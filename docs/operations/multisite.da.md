# Multisite

Multisite-tilstand lader én MRBS-kodeinstallation betjene flere logisk adskilte websteder.

```php
$multisite = true;
```

Hvert websted har en konfigurationsmappe:

```text
sites/
└── example/
    └── config.inc.php
```

Websteder vælges ved hjælp af forespørgselsstrengen:

```text
https://rooms.example.org/?site=example
```

## Isolationsmodel

Hvert websted skal minimum bruge sit eget tabelpræfiks:

```php
$db_tbl_prefix = 'example_';
```

Webstedskonfiguration kan også tilsidesætte tema, godkendelse, mail og andre indstillinger.

!!! warning

    Multisite er delt applikationskode, ikke stærk lejerisolering. En konfigurationsfejl eller applikationssårbarhed kan påvirke mere end ét websted. Brug separate installationer, hvor stærkere isolation er påkrævet.

## Operationelle overvejelser

- Sikkerhedskopier hvert websteds tabeller og konfiguration.
- Anvend opgraderinger på alle websteder sammen, fordi de deler kode.
- Test godkendelse separat for hvert websted.
- Sørg for, at genererede links bevarer webstedsvalget.
- Bekræft kiosktilstand og offentlige rapporter i hver webstedskontekst.
- Dokumenttabelpræfikser for at undgå utilsigtet vedligeholdelse på tværs af websteder.

WordPress multisite-godkendelse understøttes ikke af MRBS 1.12.2 integrationen.