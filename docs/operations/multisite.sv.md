# Multisite

Multisite-läget låter en enda MRBS-installation betjäna flera logiskt åtskilda webbplatser.

```php
$multisite = true;
```

Varje webbplats har en konfigurationskatalog:

```text
sites/
└── example/
    └── config.inc.php
```

Webbplatserna väljs med hjälp av frågesträngen:

```text
https://rooms.example.org/?site=example
```

Ange ett enda katalognamn i `site`. MRBS svarar med HTTP 403 för `.`, `..` eller namn som innehåller `/`, `\` eller en nollbyte.

## Isoleringsmodell

Varje webbplats bör minst använda sitt eget tabellprefix:

```php
$db_tbl_prefix = 'example_';
```

Webbplatskonfigurationen kan också åsidosätta tema, autentisering, e-post och andra inställningar.

!!! warning

    Multisite är delad applikationskod, inte stark hyresgästisolering. Ett konfigurationsfel eller programsårbarhet kan påverka mer än en webbplats. Använd separata distributioner där starkare isolering krävs.

## Operativa överväganden

- Säkerhetskopiera varje webbplatss tabeller och konfiguration.
- Tillämpa uppgraderingar på alla webbplatser tillsammans eftersom de delar kod.
- Testa autentisering separat för varje webbplats.
- Se till att genererade länkar behåller webbplatsvalet.
- Verifiera kioskläge och offentliga rapporter i varje platssammanhang.
- Dokumenttabellsprefix för att undvika oavsiktligt underhåll på flera ställen.

WordPress multisite-autentisering stöds inte av MRBS 1.14.2-integrationen.

[Lösenordsåterställning](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
