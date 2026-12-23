# Biztonság

A biztonság a webszervertől, PHP, adatbázistól, MRBS konfigurációtól és a kiválasztott identitásszolgáltatótól függ.

## Tartsa naprakészen a szoftvert

- **1.14.2** · Az MRBS figyelmen kívül hagyja a régi, közismert aláírókulcsot, és alapértelmezés szerint az ügyfél IP-címéhez köti a sütialapú munkameneteket.
- **1.14.1** · Az MRBS megakadályozza, hogy módosított bejelentkezési hivatkozások más webhelyekre irányítsák a felhasználókat.
- **1.14.0** · A kiadás javítja a naptárimportálás üzeneteiben és a DataTables nyomtatási nézetében előforduló XSS-hibákat.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Távolítsa el a `checklang.php` régi példányait a webkönyvtárból.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 kiadási megjegyzések](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Tartsa a PHP, az adatbázist, a webszervert és az operációs rendszert a támogatott szállítói életciklusokon belül.

## Védje a konfigurációt és az adatátvitelt

- MRBS a HTTPS számon keresztül.
- Hozzáférés korlátozása a következőre: `config.inc.php`.
- Tartsa távol az adatbázis, az SMTP, az LDAP és az API hitelesítő adatokat a forrás ellenőrzésétől.
- Ellenőrizze a TLS társ- és gazdagépneveket.
- Forgassa el a hitelesítő adatokat a feltételezett expozíció után.

## Adatbázis jogosultságok

Használjon dedikált futásidejű adatbázis-fiókot. Csak az alkalmazás által igényelt jogosultságokat adja meg. Használjon külön sémamódosító fiókot a frissítésekhez, ahol ez praktikus.

A biztonsági másolatok foglalási és felhasználói adatokat tartalmaznak, és ugyanolyan védelmet igényelnek, mint az éles adatbázis.

## Nyilvános hozzáférés

Tekintse át kifejezetten a kijelentkezett viselkedést:

- a foglalás részleteinek láthatósága;
- privát foglalások;
- keresés és nyilvános jelentések;
- kioszk mód;
- naptárexport; és
- regisztrációs nevek.

Használja a `$auth['deny_public_access']`-t, ha minden hozzáféréshez munkamenetre van szükség.

## Telepítési fájlok

Ne tegye közzé teszt segédprogramokat, SQL-parancsfájlokat, biztonsági másolatokat, naplókat vagy konfigurációs másolatokat a webszerveren keresztül. Az olyan fájlok, mint a `testdata.php`, tesztelésre szolgálnak, és nem maradhatnak nyilvánosan elérhetők.

## Naplózás

A működési hibák naplózása hitelesítő adatok vagy privát foglalási tartalom nélkül. A hitelesítő adatok naplózása alapértelmezés szerint le van tiltva, és továbbra is le van tiltva:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

Az MRBS alapértelmezés szerint kitakarja a hibanapló GET- és POST-adataiban a felhasználóneveket, jelszavakat, valamint a jelszó-visszaállítási és jelentéskulcsokat.

## Rutin felülvizsgálat

Rendszeres felülvizsgálat:

- rendszergazdai fiókok;
- terület és helyiség adminisztrátor elérhetőségei;
- nyilvános jelentéskulcsok;
- személyazonosság-szolgáltató titkai;
- biztonsági mentés helyreállítása;
- függőségi és kiadási frissítések; és
- webes és alkalmazásnaplók a váratlan hozzáféréshez.
