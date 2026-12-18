# Helyek és tárgyalók

Az MRBS telepítés magja a területek és helyiségek.

## Tervezze meg a hierarchiát

Használjon területet olyan erőforrásokhoz, amelyek megosztják az ütemezési viselkedést. A jó területhatárok a következők:

- épület vagy campus;
- egy időzóna;
- egy osztály saját adminisztrátorokkal;
- ütemterv vagy időhatározat; vagy
- közös foglalási és adatvédelmi szabályzat.

Használja ki a szobákat az emberek által fenntartott egyéni erőforrásokhoz.

## Helybeállítások

A terület adminisztrációja olyan beállításokat vezérel, mint például:

- időzóna;
- időalapú vagy időszak alapú ütemezés;
- nyitási és zárási idők;
- időrés felbontás és alapértelmezett időtartam;
- előzetes foglalási és lemondási ablakok;
- maximális foglalási időtartam és használati korlátok;
- magánélet;
- jóváhagyás, emlékeztetők és megerősítés;
- regisztráció; és
- alapértelmezett foglalási típus.

A meglévő területre mentett beállítások az adatbázisban tárolódnak.

!!! important

    `areadefaults.inc.php` alapértékeket biztosít a **új** területekhez. A módosítás nem frissíti a meglévő területeket. Szerkessze a meglévő területeket a **Tárgyalók** segítségével.

## Tárgyalóbeállítások

Adjon minden helyiségnek egyedi, felismerhető nevet. A leírások tartalmazhatnak kapacitásra, felszerelésre, hozzáférhetőségre vagy helyre vonatkozó utasításokat.

Az adminisztrátor kapcsolati mezői értesítésre és delegált kezelésre használhatók. Tartsa naprakészen a címeket, különösen akkor, ha a terület- vagy szobaadminisztrátor foglalási üzeneteket kap.

## Periódus mód

A periódus mód az óraidőket elnevezett időközökkel helyettesíti, például leckéket vagy műszakokat. Határozza meg a periódusokat a konfigurációban, mielőtt létrehozná vagy megváltoztatná az azokat használó területet.

Az élő menetrend módosításai hatással lehetnek a meglévő foglalások megjelenítésére. Tervezze meg és tesztelje a jelentős időszaki változásokat, mielőtt azokat a termelésben alkalmazná.

## Egyéni tárgyalómezők

Az MRBS további adatbázis-oszlopokat jeleníthet meg a szobákban. Az egyéni mezők sémamódosítást és konfigurálást igényelnek a címkékhez vagy a kiválasztási lehetőségekhez.

Először készítsen biztonsági másolatot az adatbázisról, és kövesse az eredeti [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/INSTALL.md) dokumentumban szereplő egyéni mezőre vonatkozó szabályokat az MRBS 1.13.3.