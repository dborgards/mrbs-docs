# Foglalási szabályzat

A foglalási szabályzat elsősorban területenként van beállítva. Használja a működési szabályok kifejezésére, ahelyett, hogy a felhasználókra hagyatkozna, hogy emlékezzenek rájuk.

## Időhatárok

A területek meghatározhatják:

- minimális és maximális értesítés a foglalás létrehozásához;
- a foglalás törlésének minimális és maximális értesítése;
- maximális foglalási időtartam;
- legkorábbi és legkésőbbi engedélyezett foglalási dátum;
- engedélyezett hétköznapokon és ünnepnapokon; és
- amikor a foglalás időszakos módban nyílik meg.

## Felhasználási korlátok

Az MRBS korlátozhatja a felhasználó foglalásainak számát vagy teljes lefoglalt idejét egy nap, hét, hónap, év vagy az összes jövőbeli foglalás során.

Területi és globális korlátok léteznek. Dokumentálja az eredményül kapott házirendet a felhasználók számára, különösen akkor, ha egyszerre több korlátozás vonatkozik.

## Egyidejű foglalások

Alapértelmezés szerint egy szoba nem tartalmazhat átfedő foglalásokat. A további szabályzat megakadályozhatja, hogy a felhasználó egyidejűleg foglaljon szobát vagy területet.

## Jóváhagyás

Ha a jóváhagyás engedélyezve van, a felelős adminisztrátorok felülvizsgálják a foglalásokat, mielőtt azok jóváhagyásra kerülnek. Konfigurálja az értesítések címzettjeit, és ellenőrizze, hogy a függőben lévő foglalásokat a megfelelő személyek látják-e.

## Rendszergazda viselkedése

A rendszergazdák hagyományosan megkerülhetnek bizonyos szabályokat. Az MRBS 1.14.2 olyan beállítást is tartalmaz, amely a rendszergazdáktól is megköveteli a foglalási szabályzat betartását.

Használja ezt, ha a házirend valódi működési vagy biztonsági korlátozást jelent, nem pedig kényelmi szabályt.

## Kivételek a szabályzat alól

Bizonyos foglalási típusok mentesülhetnek a kiválasztott limitek alól. Szűkítse meg a kivételeket, és dokumentálja, hogy miért léteznek.

A foglalás típusának módosításakor az űrlap újra ellenőrzi a maximális időtartamot. Az órák és időszakok kivételeit külön állítsa be.

```php
$exempt_types['max_duration_secs'] = ['A'];
$exempt_types['max_duration_periods'] = ['B'];
```

## Tesztelje a határeseteket

Minden fontos szabályhoz tesztelje:

- pontosan a megengedett határon;
- csak a határon kívül;
- visszatérő sorozat;
- többnapos foglalás;
- normál felhasználó;
- rendszergazda; és
- területek között mozgott foglalás.
