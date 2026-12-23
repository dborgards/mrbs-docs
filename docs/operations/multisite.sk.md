# Multisite

Režim viacerých lokalít umožňuje jednej inštalácii MRBS obsluhovať viacero logicky oddelených lokalít.

```php
$multisite = true;
```

Každá lokalita má konfiguračný adresár:

```text
sites/
└── example/
    └── config.inc.php
```

Stránky sa vyberajú pomocou reťazca dopytu:

```text
https://rooms.example.org/?site=example
```

Pre `site` zadajte názov jediného adresára. Pre `.`, `..` alebo názvy obsahujúce `/`, `\` či nulový bajt vráti MRBS HTTP 403.

## Model izolácie

Každá lokalita by mala používať svoju vlastnú predponu tabuľky minimálne:

```php
$db_tbl_prefix = 'example_';
```

Konfigurácia lokality môže tiež prepísať tému, overenie, poštu a ďalšie nastavenia.

!!! warning

    Multisite je kód zdieľanej aplikácie, nie silná izolácia nájomníkov. Chyba konfigurácie alebo zraniteľnosť aplikácie môže ovplyvniť viac ako jednu lokalitu. Ak sa vyžaduje silnejšia izolácia, použite samostatné nasadenia.

## Prevádzkové úvahy

- Zálohujte tabuľky a konfiguráciu každej lokality.
- Aplikujte inovácie na všetky lokality spoločne, pretože zdieľajú kód.
- Otestujte autentifikáciu samostatne pre každú lokalitu.
- Zabezpečte, aby si vygenerované odkazy zachovali výber lokality.
- Overte režim kiosku a verejné hlásenia v každom kontexte lokality.
- Predpony tabuľky dokumentov, aby sa zabránilo náhodnej údržbe medzi lokalitami.

Overenie viacerých lokalít WordPress nie je podporované integráciou MRBS 1.14.2.

[Obnovenie hesla](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
