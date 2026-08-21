# Prvé nastavenie

Pred sprístupnením MRBS bežným používateľom vykonajte nasledujúce kroky.

## Vytvorte prvého správcu

Predvolená metóda autentifikácie je `db`. Pri novej inštalácii vás MRBS požiada o vytvorenie prvého administrátorského účtu.

Použite jedinečný účet so silným heslom. Vytvorte samostatné účty bez správcu pre bežné rezervácie namiesto použitia účtu správcu na každodennú prácu.

Ak ste vybrali inú metódu autentifikácie, pred pokračovaním definujte mapovanie správcov. Pozrite si [Autentifikáciu](../authentication/index.md).

## Vytvorte oblasť

**Oblasť** zoskupuje zdroje, ktoré majú spoločnú polohu, časový rozvrh alebo pravidlá rezervácie. Príkladom je budova, kancelária, kampus alebo zbierka zariadení.

1. Prihláste sa ako správca.
2. Otvorte **Zdroje**.
3. Pridajte oblasť.
4. Nastavte jej časové pásmo, otváracie hodiny, časové rozlíšenie a pravidlá rezervácie.
5. Uložte oblasť.

Nastavenia oblasti uložené v databáze sa vzťahujú na túto oblasť. Zmeny `areadefaults.inc.php` alebo ekvivalentné prepísania ovplyvňujú iba oblasti vytvorené neskôr.

## Vytvorte zdroj

Každý rezervovateľný prostriedok je reprezentovaný ako zdroj.

1. Otvorte oblasť v časti **Zdroje**.
2. Pridajte zdroj.
3. Dajte mu jasný názov a popis.
4. V prípade potreby pridajte kontaktné údaje alebo adresu správcu.
5. Uložte zdroj.

Zdroje môžu predstavovať viac než len fyzické zasadacie miestnosti – napríklad vozidlá, vybavenie, stoly alebo učebné priestory.

## Urobte si skúšobnú rezerváciu

Otvorte zobrazenie kalendára, vyberte dostupný časový úsek a vytvorte krátku testovaciu rezerváciu. Overte si, že:

- rezervácia sa objaví pri očakávanom zdroji a v správnom časovom pásme;
- ďalšia prekrývajúca sa rezervácia je zamietnutá;
- tvorca môže upraviť alebo vymazať rezerváciu;
- správca to môže spravovať; a
- nakonfigurovaní príjemcovia e-mailu dostanú správu.

Po dokončení overenia vymažte testovaciu rezerváciu.

## Skontrolujte inštaláciu

Ako správca otvorte **Pomocník** a potvrďte:

- MRBS uvádza verziu 1.12.2;
- očakávaný databázový systém je pripojený;
- zamýšľané metódy autentifikácie a relácie sú aktívne;
- čas servera a časové pásmo zdroja sú správne; a
- požadované rozšírenia PHP sú načítané.

Potom skontrolujte:

- [Bezpečnosť](../operations/security.md)
- [Používatelia a povolenia](../admin-guide/users-and-permissions.md)
- [Zásady rezervácie](../admin-guide/booking-policies.md)
- [E-mailové upozornenia](../admin-guide/email.md)
