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
- A dokumentumtábla előtagjai a véletlen, több telephelyen végzett karbantartás elkerülése érdekében.

A WordPress többhelyes hitelesítését a MRBS 1.12.2-es integráció nem támogatja.