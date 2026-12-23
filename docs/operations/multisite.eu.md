# Multigune

Gune anitzeko moduak MRBS kodearen instalazio bakar batekin logikoki bereizitako hainbat gune zerbitzatzea ahalbidetzen du.

```php
$multisite = true;
```

Gune bakoitzak konfigurazio direktorio bat du:

```text
sites/
└── example/
    └── config.inc.php
```

Guneak kontsulta-katearen bidez hautatzen dira:

```text
https://rooms.example.org/?site=example
```

Eman direktorio bakar baten izena `site` parametroan. MRBSk HTTP 403 itzultzen du `.` edo `..` balioetarako eta `/`, `\` edo byte nulua duten izenetarako.

## Isolamendu eredua

Gune bakoitzak bere taula-aurrizkia erabili beharko luke gutxienez:

```php
$db_tbl_prefix = 'example_';
```

Gunearen konfigurazioak gaia, autentifikazioa, posta eta bestelako ezarpenak gainidatzi ditzake.

!!! warning

    Gune anitzeko moduak aplikazio-kodea partekatzen du; ez du bezeroen arteko isolamendu sendorik eskaintzen. Konfigurazio-errore batek edo aplikazioaren ahultasun batek gune bati baino gehiagori eragin diezaioke. Erabili instalazio bereiziak isolamendu sendoagoa behar denean.

## Kontsiderazio operatiboak

- Egin gune guztietako taulen eta konfigurazioaren babeskopiak.
- Aplikatu bertsio berritzeak gune guztietan batera, kodea partekatzen dutelako.
- Probatu autentifikazioa gune bakoitzeko bereizita.
- Ziurtatu sortutako estekek gunearen hautaketa mantentzen dutela.
- Egiaztatu kiosko modua eta txosten publikoak gune bakoitzean.
- Dokumentatu taulen aurrizkiak, nahi gabe beste gune batean mantentze-lanak ez egiteko.

MRBS 1.14.2 bertsioaren WordPress integrazioak ez du gune anitzeko autentifikazioa onartzen.

[Pasahitza berrezarri](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
