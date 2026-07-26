# Opakujúce sa rezervácie

Opakované rezervácie vytvárajú sériu z jedného rezervačného formulára. Sú užitočné pre týždenné tímové stretnutia, mesačné hodnotenia, vyučovacie obdobia a iné pravidelné udalosti.

## Vytvorte sériu

Keď je k dispozícii opakovanie:

1. Vytvorte rezerváciu normálne.
2. Povoľte možnosť opakovania.
3. Vyberte vzor a interval opakovania.
4. Nastavte dátum ukončenia série.
5. Skontrolujte vygenerované dátumy a uložte.

Presné ponúkané vzory závisia od nakonfigurovaného režimu kalendára.

## Mesačné pozície

MRBS rozlišuje medzi očíslovaným dňom v týždni a posledným dňom v týždni v mesiaci.

- **Piaty pondelok** vytvorí výskyt iba v mesiacoch, ktoré obsahujú päť pondelkov.
- **Minulý pondelok** používa štvrtý pondelok, keď má mesiac iba štyri.

Rovnaké rozlíšenie platí pri spätnom počítaní od konca mesiaca.

## Konflikty a limity

Kontroluje sa každý vygenerovaný výskyt. Séria môže zlyhať, keď:

- jeden alebo viac dátumov je v rozpore s existujúcou rezerváciou;
- udalosť porušuje politiku oblasti;
- séria presahuje nakonfigurovaný maximálny počet záznamov; alebo
- požadovaný dátum ukončenia je mimo povoleného rezervačného okna.

MRBS 1.12.2 predvolene nastaví maximálne 366 vygenerovaných záznamov. Administrátori môžu zmeniť `$max_rep_entrys`, ale mali by zachovať praktický limit, aby sa predišlo náhodným veľkým sériám.

## Zmeňte alebo odstráňte sériu

Pri úprave alebo odstraňovaní opakovanej rezervácie rozlišuje MRBS medzi jedným výskytom a sériou.

Pre výnimku, napríklad presunutú schôdzu, použite zmenu s jedným výskytom. Zmeňte sériu, keď sa zmení samotný plán.

!!! warning

    Pred vymazaním alebo podstatnou zmenou dlhotrvajúcej série overte, či už boli jednotlivé výskyty upravené. Akcia v rámci celej série môže ovplyvniť viac rezervácií, ako sa plánovalo.