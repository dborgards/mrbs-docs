# Követelmények

Az MRBS 1.13.3 egy PHP alkalmazás, amelyet a MySQL, a MariaDB vagy a PostgreSQL támogat. A fájlok telepítése előtt készítse elő az alkalmazáskiszolgálót és az adatbázist.

## Támogatott platform

| Összetevő | Minimum | Ajánlott |
| --- | --- | --- |
| PHP | 7.2.5 | Jelenleg támogatott PHP kiadás |
| MySQL | 5.5.3 | 5.7.5 vagy újabb |
| MariaDB | Kompatibilis MySQL kiadás | 10.0.2 vagy újabb |
| PostgreSQL | 8.2 | Jelenleg támogatott PostgreSQL kiadás |
| Böngésző | Modern böngésző | JavaScript engedélyezve |

Az MRBS bármely, a PHP által támogatott webszerveren futhat. Gyakori választás az Apache, az nginx PHP-FPM-mel és az IIS.

!!! note "Verzió hatóköre"

    Ezeket a követelményeket az MRBS 1.13.3. Az operációs rendszer és az adatbázis szállítója újabb támogatott verziókat írhat elő.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/AUTHENTICATION.md)

## PHP-bővítmények

Telepítse a használni kívánt adatbázis bővítményét az alábbi szükséges és ajánlott bővítményekkel együtt.

| Kiterjesztés | Állapot | Cél |
| --- | --- | --- |
| `iconv` | Kötelező | Karakterkészlet-átalakítás és nemzetközivé tétel |
| `pdo_mysql` | MySQL/MariaDB esetén szükséges | Adatbázis kapcsolat |
| `pdo_pgsql` | Kötelező ehhez: PostgreSQL | Adatbázis kapcsolat |
| `intl` | Ajánlott | Nyelv-érzékeny formázás és leválogatás |
| `mbstring` | Ajánlott | Többbyte-os karakterlánckezelés |

Más funkciók további bővítést igényelhetnek. LDAP hitelesítés szükséges `ldap`; IMAP-hitelesítés szükséges: `imap`; és néhány integrációnak saját követelményei vannak.

Ellenőrizze az aktív parancssori PHP telepítést a következővel:

```console
php --version
php --modules
```

A webszerver eltérő PHP telepítést használhat. A beállítás után a rendszergazda megnyithatja a **Súgót** az MRBS oldalon, hogy megtekinthesse a PHP verziót és a webalkalmazás által használt bővítményeket.

## Adatbázis hozzáférés

Létrehozás:

- egy üres adatbázis az MRBS számára;
- az MRBS adatbázis-fiók futás közben használható; és
- hitelesítő adatok sémamódosítási jogokkal a telepítéshez és a frissítésekhez.

A frissítési fiók elkülönülhet az alacsonyabb jogosultságokkal rendelkező futásidejű fióktól. Frissítés előtt mindig készítsen biztonsági másolatot az adatbázisról.

## Mielőtt folytatná

Tudnia kell:

- a lefoglalt szobák időzónája;
- hogy a MySQL/MariaDB vagy a PostgreSQL címet fogja-e használni;
- az adatbázis gazdagép, név, felhasználónév és jelszó;
- az a nyilvános URL, amelyen az MRBS kiszolgálásra kerül; és
- amelyet használni szándékozik [hitelesítési módszer](../authentication/index.md).

Folytassa a következővel: [Telepítés](installation.md).
