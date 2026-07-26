# Ismétlődő foglalások

Az ismétlődő foglalások sorozatot hoznak létre egy foglalási űrlapból. Hasznosak heti csapattalálkozókhoz, havi áttekintésekhez, tanítási időszakokhoz és egyéb rendszeres eseményekhez.

## Hozz létre egy sorozatot

Amikor elérhető az ismétlődés:

1. Foglaljon a szokásos módon.
2. Engedélyezze az ismétlés opciót.
3. Válassza ki az ismétlődési mintát és az intervallumot.
4. Állítsa be a sorozat befejezési dátumát.
5. Tekintse át a generált dátumokat, és mentse el.

A kínált pontos minták a konfigurált naptár módtól függenek.

## Havi pozíciók

A MRBS különbséget tesz a számozott hétköznapok és a hónap utolsó hétköznapjai között.

- A **Ötödik hétfő** csak öt hétfőt tartalmazó hónapokban hoz létre előfordulást.
- **Múlt hétfő** a negyedik hétfőt használja, amikor egy hónapban csak négy van.

Ugyanez a különbségtétel vonatkozik a hónap végétől visszafelé történő számolásra is.

## Konfliktusok és korlátok

Minden generált előfordulást ellenőriznek. Egy sorozat meghiúsulhat, ha:

- egy vagy több dátum ütközik egy meglévő foglalással;
- egy esemény területpolitikát sért;
- a sorozat meghaladja a bejegyzések konfigurált maximális számát; vagy
- a kért befejezési dátum kívül esik a megengedett foglalási ablakon.

MRBS Az 1.12.2 alapértelmezés szerint legfeljebb 366 generált bejegyzést tartalmaz. Az adminisztrátorok módosíthatják az `$max_rep_entrys` számot, de be kell tartaniuk a gyakorlati korlátokat a véletlen nagy sorozatok elkerülése érdekében.

## Sorozat módosítása vagy törlése

Ismételt foglalás szerkesztésekor vagy törlésekor a MRBS különbséget tesz egyetlen előfordulás és a sorozat között.

Egyetlen előfordulású módosítást használjon kivételekhez, például áthelyezett értekezletekhez. Változtassa meg a sorozatot, ha maga az ütemezés megváltozott.

!!! warning

    Egy régóta futó sorozat törlése vagy lényeges módosítása előtt ellenőrizze, hogy az egyes előfordulások már módosultak-e. A sorozat egészére kiterjedő akció a tervezettnél több foglalást érinthet.