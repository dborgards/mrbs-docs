# Prvé nastavenie

Pred sprístupnením MRBS bežným používateľom vykonajte nasledujúce kroky.

## Vytvorte prvého správcu

Predvolená metóda autentifikácie je `db`. Pri novej inštalácii vás MRBS požiada o vytvorenie prvého administrátorského účtu.

Použite jedinečný účet so silným heslom. Vytvorte samostatné účty bez správcu pre bežné rezervácie namiesto použitia účtu správcu na každodennú prácu.

Ak ste vybrali iný overovací server, pred pokračovaním definujte jeho mapovanie administrátora. Pozri [Autentifikácia](../authentication/index.md).

## Vytvorte oblasť

**oblasť** zoskupuje miestnosti, ktoré majú spoločnú polohu, časový rozvrh alebo politiku rezervácie. Medzi príklady patrí budova, kancelária, kampus alebo zbierka zariadení.

1. Prihláste sa ako správca.
2. Otvorte **Zdroje**.
3. Pridajte oblasť.
4. Nastavte jej časové pásmo, otváracie hodiny, časové rozlíšenie a pravidlá rezervácie.
5. Uložte oblasť.

Nastavenia oblasti uložené v databáze sa vzťahujú na túto oblasť. Zmeny `areadefaults.inc.php` alebo ekvivalentné prepísania ovplyvňujú iba oblasti vytvorené neskôr.

## Vytvorte zdroj

Každý rezervovateľný zdroj je reprezentovaný ako miestnosť.

1. Otvorte oblasť z **Izby**.
2. Pridajte miestnosť.
3. Dajte mu jasný názov a popis.
4. V prípade potreby pridajte kontaktné údaje alebo adresu správcu.
5. Uložte miestnosť.

Miestnosti môžu predstavovať viac než len fyzické zasadacie miestnosti – napríklad vozidlá, vybavenie, stoly alebo učebné priestory.

## Urobte si skúšobnú rezerváciu

Otvorte zobrazenie kalendára, vyberte dostupný časový úsek a vytvorte krátku testovaciu rezerváciu. Overte si, že:

- rezervácia sa objaví v očakávanej miestnosti a časovom pásme;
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
- čas servera a časové pásmo miestnosti sú správne; a
- požadované rozšírenia PHP sú načítané.

Potom skontrolujte:

- [Bezpečnosť](../operations/security.md)
- [Používatelia a povolenia](../admin-guide/users-and-permissions.md)
- [Zásady rezervácie](../admin-guide/booking-policies.md)
- [E-mailové upozornenia](../admin-guide/email.md)
