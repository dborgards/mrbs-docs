# Riešenie problémov

Začnite príznakom a potom overte príslušnú vrstvu bez odhalenia poverení.

## Prázdna stránka alebo chyba servera

1. Skontrolujte webový server a protokoly chýb PHP.
2. Potvrďte, že verzia PHP spĺňa požiadavku.
3. Skontrolujte syntax PHP:

   ```console
   php -l config.inc.php
   ```

4. Overte oprávnenia súboru a cestu k súboru PHP.
5. Potvrďte, že sú načítané požadované rozšírenia.

## Pripojenie k databáze zlyhá

Skontrolujte `$dbsys`, hostiteľ, port, názov databázy, používateľské meno, heslo a predponu tabuľky. Potvrďte, že je nainštalovaný zodpovedajúci ovládač PDO a otestujte prístup k sieti alebo soketu z hostiteľa aplikácie.

Nevkladajte produkčné poverenia do problému.

## Prihlásenie zlyhá

Zistite, či je chyba v spracovaní relácie alebo overení poverení. Potom skontrolujte:

- nakonfigurované `$auth["session"]` a `$auth["type"]`;
- dostupnosť poskytovateľa identity a TLS;
- používateľské filtre, roly, skupiny alebo atribúty;
- deaktivované alebo vypršané účty; a
- PHP rozšírení požadovaných backendom.

Pre prístup správcu si ponechajte samostatný postup obnovy.

## Časy sú zlé

Overte si časové pásmo miestnosti, časové pásmo oblasti, globálne časové pásmo `$timezone`, PHP a prechod na letný čas. Použite časové pásmo miestností, nie nevyhnutne server alebo správcu.

## Email neprichádza

Overte povolenú udalosť a rolu príjemcu, potom skontrolujte adresu odosielateľa, backend, prenos SMTP, autentifikáciu, TLS a protokoly poštového servera. Samostatne otestujte vytvorenie, zmenu a odstránenie.

## Zmena konfigurácie nemá žiadny účinok

Bežné príčiny zahŕňajú:

- úprava predvoleného súboru namiesto `config.inc.php`;
- zmena predvolených hodnôt oblasti, keď má existujúca oblasť nastavenia databázy;
- úprava iného nasadenia alebo lokality v režime viacerých lokalít;
- PHP ukladanie operačných kódov do vyrovnávacej pamäte; a
- neskoršie priradenie konfigurácie prepíše predchádzajúce.

## Zbierajte užitočnú diagnostiku

Zaznamenajte si verziu MRBS, verziu PHP, typ databázy, zoznam relevantných rozšírení, presnú chybu, ovplyvnenú stránku a minimálnu reprodukciu. Upravte prihlasovacie údaje, identifikátory relácie, e-mailové adresy a údaje o súkromných rezerváciách.