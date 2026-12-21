# Keresés és jelentések

A keresés segít a felhasználóknak a foglalások megtalálásában. A jelentések strukturált eredményeket biztosítanak egy dátumtartományra vonatkozóan, és exportálhatók.

## Keresés

Használja a keresést, ha ismeri a foglalás címének, leírásának, alkotójának vagy más indexelt mezőnek egy részét. Az eredmények oldalszámozva vannak; az alapértelmezett oldalméretet a `$search["count"]` szabályozza.

A privát mezők és a foglalási adatok továbbra is a hozzáférés ellenőrzése alatt állnak.

## Jelentések

A jelentések a következők szerint szűrhetők:

- dátumtartomány;
- terület vagy szoba;
- foglalás típusa;
- alkotó;
- leírás vagy egyéb foglalási mezők; és
- egyéni mezők hozzáadva az adatbázishoz.

Az alapértelmezett jelentési időszak 60 nap az MRBS 1.14.0-ban.

## Exportálás

A jelentéstől és a telepítés konfigurációjától függően az eredmények letölthetők CSV-ként, táblázatként vagy más támogatott formátumban.

A naptárbejegyzések iCalendar-adatként is exportálhatók. Ez a naptárkliensekkel és más ütemezési rendszerekkel való cserére szolgál.

A CSV-export aposztrófot tesz a következő karakterekkel kezdődő szövegek elé: `=`, `+`, `-`, `@`, `TAB`, `CR`. A számok változatlanok.

```text
@team  →  '@team
-12    →  -12
```

## Nyilvános jelentések

Az adminisztrátorok normál hitelesítés nélkül is megjeleníthetik a kiválasztott jelentéseket jelentéskulcsok és engedélyezési listák használatával. Ez alapértelmezés szerint le van tiltva.

!!! warning

    A nyilvános jelentésekhez való hozzáférés felfedheti a foglalási információkat. Korlátozza az engedélyezett területeket és szobákat, használjon kitalálhatatlan kulcsokat, és ellenőrizze az eredményt kijelentkezve a hivatkozás közzététele előtt.
