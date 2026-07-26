# Multigune

Gune anitzeko moduak MRBS kode instalazio batek logikoki bereizitako hainbat gune hornitzeko aukera ematen du.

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

## Isolamendu eredua

Gune bakoitzak bere taula-aurrizkia erabili beharko luke gutxienez:

```php
$db_tbl_prefix = 'example_';
```

Gunearen konfigurazioak gaia, autentifikazioa, posta eta bestelako ezarpenak gainidatzi ditzake.

!!! warning

    Multisite aplikazio-kode partekatua da, ez maizterraren isolamendu sendoa. Konfigurazio-erroreak edo aplikazioaren ahultasun batek gune bati baino gehiagori eragin diezaioke. Erabili inplementazio bereiziak isolamendu sendoagoa behar den lekuetan.

## Kontsiderazio operatiboak

- Egin gune guztietako taulen eta konfigurazioaren babeskopiak.
- Aplikatu bertsio berritzeak gune guztietan batera, kodea partekatzen dutelako.
- Probatu autentifikazioa gune bakoitzeko bereizita.
- Ziurtatu sortutako estekek gunearen hautaketa mantentzen dutela.
- Egiaztatu kiosko modua eta txosten publikoak gune bakoitzean.
- Dokumentu-taulen aurrizkiak ustekabeko guneen arteko mantentze-lanak saihesteko.

WordPress gune anitzeko autentifikazioa ez da onartzen MRBS 1.12.2 integrazioak.