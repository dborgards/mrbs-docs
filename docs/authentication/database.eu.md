# Datu-basearen autentifikazioa

`db` metodo lehenetsiak erabiltzaileak, pasahitzen hashak, profil-eremuak eta sarbide-mailak gordetzen ditu MRBS datu-basean.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Hasierako administratzailea

Instalazio huts batean, MRBS lehen administratzailearen kontua eskatzen du. Ondoren, administratzaileek erabiltzaileak kudeatzen dituzte web interfazearen bidez.

## Erabiltzaileen administrazioa

Datu-basearen autentifikazioak onartzen du:

- erabiltzaileak sortzea eta ezabatzea;
- administratzaileen sarbide-mailak;
- pasahitz aldaketak eta berrezarri;
- profileko eremuak, hala nola bistaratzeko izena eta posta elektronikoa; eta
- hautatutako eremuak erabiltzaileen aldaketetatik babestea.

Babestutako eremu lehenetsiak hauek dira:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

## Pasahitza berrezarri

Pasahitza berrezartzea erabiltzailearen baliozko helbide elektronikoaren eta zuzen konfiguratutako irteerako posta baten araberakoa da. Berrezarri gakoak bizitza mugatua du:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Probatu berrezartze-fluxu osoa kontua berreskuratzeko fidatu aurretik.

## Erabiltzailea ezabatzea

MRBS erreserbak aipatzen dituen erabiltzaileak ezabatzea eragotzi dezake:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Honek atribuzioa eta txostenaren osotasuna gorde dezake. Erabaki zure atxikipen- eta pribatutasun-politika kontuaren erregistroa gordetzearen edo datu pertsonalak kentzearen alde egiten duen.

## Orientazio operatiboa

- Eman pertsona bakoitzari banakako kontu bat.
- Ez partekatu administratzailearen kredentzialak.
- Babestu pasahitza berrezartzeko erabilitako posta bidalketa.
- Berrikusi administratzaileen kontuak aldizka.
- Egin datu-basearen babeskopia, identitate-biltegi osoa duelako.