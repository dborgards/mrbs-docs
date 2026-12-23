# Provoz více webů

Režim více webů umožňuje, aby jedna instalace kódu MRBS obsluhovala několik logicky oddělených webů.

```php
$multisite = true;
```

Každý web má konfigurační adresář:

```text
sites/
└── example/
    └── config.inc.php
```

Web se vybírá parametrem v adrese URL:

```text
https://rooms.example.org/?site=example
```

Pro `site` zadejte název jediného adresáře. Pro `.`, `..` nebo názvy obsahující `/`, `\` či nulový bajt vrátí MRBS HTTP 403.

## Způsob oddělení webů

Každý web by měl používat vlastní předponu tabulky minimálně:

```php
$db_tbl_prefix = 'example_';
```

Konfigurace webu může také změnit nastavení vzhledu, ověřování, pošty a dalších funkcí.

!!! warning

    V režimu více webů se sdílí kód aplikace; nejde o silné oddělení jednotlivých instancí. Chyba konfigurace nebo zranitelnost aplikace může zasáhnout více webů. Potřebujete-li silnější izolaci, použijte samostatná nasazení.

## Provozní úvahy

- Zálohujte tabulky a konfiguraci každého webu.
- Aktualizujte všechny weby společně, protože sdílejí stejný kód.
- Ověřování otestujte pro každý web zvlášť.
- Zajistěte, aby vygenerované odkazy zachovaly výběr webu.
- Ověřte režim kiosku a veřejné sestavy v kontextu každého webu.
- Zdokumentujte předpony tabulek, aby při údržbě nedošlo k záměně webů.

Integrace MRBS 1.14.2 nepodporuje ověřování prostřednictvím sítě webů WordPress Multisite.

[Obnova hesla](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
