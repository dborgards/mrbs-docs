# Multisite

Večmestni način omogoča, da ena namestitev MRBS uporablja več logično ločenih spletnih mest.

```php
$multisite = true;
```

Vsako spletno mesto ima konfiguracijski imenik:

```text
sites/
└── example/
    └── config.inc.php
```

Spletna mesta so izbrana s poizvedbenim nizom:

```text
https://rooms.example.org/?site=example
```

Za `site` navedite ime enega imenika. Za `.`, `..` ali imena z `/`, `\` ali ničelnim bajtom MRBS vrne HTTP 403.

## Izolacijski model

Vsako spletno mesto mora uporabljati vsaj svojo predpono tabele:

```php
$db_tbl_prefix = 'example_';
```

Konfiguracija spletnega mesta lahko tudi preglasi temo, preverjanje pristnosti, pošto in druge nastavitve.

!!! warning

    Multisite je deljena koda aplikacije, ne močna izolacija najemnika. Konfiguracijska napaka ali ranljivost aplikacije lahko vpliva na več kot eno spletno mesto. Uporabite ločene uvedbe, kjer je potrebna močnejša izolacija.

## Operativni vidiki

- Varnostno kopirajte tabele in konfiguracijo vseh spletnih mest.
- Uporabite nadgradnje za vsa spletna mesta skupaj, ker imajo skupno kodo.
- Preizkusite avtentikacijo posebej za vsako stran.
- Zagotovite, da ustvarjene povezave ohranijo izbiro spletnega mesta.
- Preverite način kioska in javna poročila v kontekstu vsakega mesta.
- Predpone mize za dokumente, da se izognete nenamernemu vzdrževanju na drugem mestu.

Integracija MRBS 1.14.2 ne podpira avtentikacije WordPress na več mestih.

[Ponastavitev gesla](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
