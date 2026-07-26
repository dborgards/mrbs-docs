# Multisite

Režim více míst umožňuje, aby jedna instalace kódu MRBS obsluhovala několik logicky oddělených míst.

```php
$multisite = true;
```

Každý web má konfigurační adresář:

```text
sites/
└── example/
    └── config.inc.php
```

Stránky se vybírají pomocí řetězce dotazu:

```text
https://rooms.example.org/?site=example
```

## Izolační model

Každý web by měl používat vlastní předponu tabulky minimálně:

```php
$db_tbl_prefix = 'example_';
```

Konfigurace webu může také přepsat nastavení motivu, ověřování, pošty a dalších.

!!! warning

    Multisite je sdílený kód aplikace, nikoli silná izolace tenantů. Chyba konfigurace nebo zranitelnost aplikace může ovlivnit více než jeden web. Pokud je vyžadována silnější izolace, použijte samostatná nasazení.

## Provozní úvahy

- Zálohujte tabulky a konfiguraci každého webu.
- Používejte upgrady na všechny weby společně, protože sdílejí kód.
- Otestujte autentizaci zvlášť pro každý web.
- Zajistěte, aby vygenerované odkazy zachovaly výběr webu.
- Ověřte režim veřejného terminálu a veřejné zprávy v kontextu každého webu.
- Předpony tabulek dokumentů, aby se zabránilo náhodné údržbě mezi pracovišti.

Vícemístná autentizace WordPress není podporována integrací MRBS 1.12.2.