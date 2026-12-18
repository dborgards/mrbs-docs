# Datu-basearen autentifikazioa

`db` metodo lehenetsiak erabiltzaileak, pasahitzen hashak, profil-eremuak eta sarbide-mailak gordetzen ditu MRBSren datu-basean.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Hasierako administratzailea

Instalazio huts batean, MRBSk lehen administratzailearen kontua eskatzen du. Ondoren, administratzaileek erabiltzaileak web-interfazearen bidez kudeatzen dituzte.

## Erabiltzaileen administrazioa

Datu-basearen autentifikazioak onartzen du:

- erabiltzaileak sortzea eta ezabatzea;
- administratzaileen sarbide-mailak;
- pasahitzak aldatzea eta berrezartzea;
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

Aktibatu aukera hau helbide elektroniko bakarrak eskatzeko. Egiaztatu lehenik bikoiztuak.

```php
$auth['db']['unique_email'] = true;
```

## Pasahitza berrezarri

`db` erabiltzean, pasahitza berrezartzeko, ezarri URL publiko osoa `$url_base` aldagaian, protokoloa, ostalaria eta bidea barne. Bestela, esteka ezkutatu eta eskaerak saioa hasteko orrira bideratzen dira.

```php
$url_base = "https://example.org/mrbs";
```

Pasahitza berrezartzea erabiltzailearen baliozko helbide elektronikoaren eta zuzen konfiguratutako irteerako posta baten araberakoa da. Berrezarri gakoak bizitza mugatua du:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Probatu berrezartze-fluxu osoa kontua berreskuratzeko fidatu aurretik.

## Erabiltzailea ezabatzea

MRBSk erreserbetan aipatzen diren erabiltzaileak ezabatzea eragotz dezake:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Horrek egiletza eta txostenen osotasuna gorde ditzake. Zehaztu atxikipen- eta pribatutasun-politikak kontuaren erregistroa gordetzea edo datu pertsonalak kentzea eskatzen duen.

## Orientazio operatiboa

- Eman pertsona bakoitzari banakako kontu bat.
- Ez partekatu administratzailearen kredentzialak.
- Babestu pasahitza berrezartzeko erabilitako posta bidalketa.
- Berrikusi administratzaileen kontuak aldizka.
- Egin datu-basearen babeskopia, identitate-biltegi osoa duelako.
