# Vyhľadávanie a prehľady

Vyhľadávanie pomáha používateľom nájsť rezervácie. Prehľady poskytujú štruktúrované výsledky pre rozsah dátumov a možno ich exportovať.

## Hľadať

Vyhľadávanie použite, keď poznáte časť názvu rezervácie, popisu, tvorcu alebo iného indexovaného poľa. Výsledky sú stránkované; predvolená veľkosť stránky je riadená `$search["count"]`.

Súkromné polia a podrobnosti rezervácie zostávajú predmetom kontroly prístupu.

## Správy

Prehľady je možné filtrovať podľa:

- rozsah dátumov;
- oblasť alebo miestnosť;
- typ rezervácie;
- tvorca;
- popis alebo iné rezervačné polia; a
- vlastné polia pridané do databázy.

Predvolené obdobie prehľadu je 60 dní v MRBS 1.12.2.

## Exportovať

V závislosti od zostavy a konfigurácie inštalácie je možné výsledky stiahnuť ako CSV, tabuľkový procesor alebo iné podporované formáty.

Záznamy kalendára je možné exportovať aj ako údaje iCalendar. Toto je určené na výmenu s kalendárovými klientmi a inými plánovacími systémami.

## Verejné správy

Správcovia môžu sprístupniť vybrané zostavy bez bežnej autentifikácie pomocou kľúčov zostáv a zoznamov povolených. Toto je predvolene vypnuté.

!!! warning

    Prístup k verejnej správe môže odhaliť informácie o rezervácii. Pred zverejnením odkazu obmedzte povolené oblasti a miestnosti, použite neuhádnuteľné kľúče a overte výsledok bez prihlásenia.