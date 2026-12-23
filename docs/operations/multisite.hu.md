# Több webhely

A többhelyes mód lehetővé teszi, hogy egy MRBS kódtelepítés több logikailag különálló webhelyet szolgáltasson ki.

```php
$multisite = true;
```

Minden webhelynek van konfigurációs könyvtára:

```text
sites/
└── example/
    └── config.inc.php
```

A webhelyek kiválasztása a lekérdezési karakterlánc segítségével történik:

```text
https://rooms.example.org/?site=example
```

A `site` értékeként egyetlen könyvtárnevet adjon meg. A `.` és `..` értékekre, illetve a `/`, `\` jelet vagy nullbájtot tartalmazó nevekre az MRBS HTTP 403 választ ad.

## Izolációs modell

Minden webhelynek legalább a saját táblázat előtagját kell használnia:

```php
$db_tbl_prefix = 'example_';
```

A webhely konfigurációja felülírhatja a témát, a hitelesítést, a levelezési és egyéb beállításokat is.

!!! warning

    A több webhely megosztott alkalmazáskód, nem pedig erős bérlői elkülönítés. Egy konfigurációs hiba vagy az alkalmazás biztonsági rése egynél több webhelyet is érinthet. Használjon külön telepítéseket, ahol erősebb elszigetelésre van szükség.

## Működési szempontok

- Készítsen biztonsági másolatot minden webhely táblájáról és konfigurációjáról.
- Alkalmazza együtt a frissítéseket az összes webhelyre, mert megosztják a kódot.
- Minden webhelyhez külön tesztelje a hitelesítést.
- Győződjön meg arról, hogy a generált linkek megtartják a kiválasztott webhelyet.
- Ellenőrizze a kioszk módot és a nyilvános jelentéseket az egyes webhelyek kontextusában.
- Dokumentálja a táblaelőtagokat, hogy a karbantartás véletlenül se érintsen más webhelyet.

A WordPress többhelyes hitelesítését az MRBS 1.14.2-s integráció nem támogatja.

[Jelszó visszaállítása](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
