# Inovácia

Aktualizáciu MRBS považujte za zmenu aplikácie aj databázy.

## Pred inováciou

1. Prečítajte si poznámky k vydaniu pre každú verziu, ktorá sa prekračuje.
2. Zálohujte databázu a overte, či je možné ju obnoviť.
3. Zálohujte `config.inc.php`, vlastné motívy, súbory často kladených otázok o lokalite a ďalšie miestne zmeny.
4. Zaznamenajte si aktuálne číslo PHP, databázu, autentifikáciu a konfiguráciu pošty.
5. Naplánujte obdobie údržby výrobných systémov.

!!! warning

    Neprepisujte inštaláciu a predpokladajte, že lokálne zmeny prežijú. Porovnajte svoju konfiguráciu s novou vzorkou a znova použite úmyselné prepísania.

## Nahraďte súbory aplikácie

Nainštalujte čistú kópiu nového vydania. Prenášajte ďalej súbory špecifické pre lokalitu, nie staré súbory aplikácií.

Konkrétne:

- začať od nového `config.inc.php-sample`;
- preniesť požadované hodnoty zo starého `config.inc.php`;
- zámerne znova použiť vlastné témy a obsah často kladených otázok; a
- nenahrádzajte nové predvolené súbory starými kópiami.

## Aktualizácia databázy

MRBS aktualizuje podporované historické schémy automaticky pri prvom spustení aplikácie. Môže požadovať poverenia databázy s právami na zmenu tabuliek.

Ak bežný účet aplikácie nemôže meniť schému, použite vyhradený účet na aktualizáciu.

## Overenie

Po inovácii otestujte:

- prihlásenie a odhlásenie;
- administrátorský prístup;
- zobrazenie dňa, týždňa a mesiaca;
- vytvárať, upravovať a mazať;
- opakujúce sa rezervácie;
- schválenie a registrácia, ak sú povolené;
- vyhľadávanie, správy a export;
- doručovanie e-mailov; a
- pozadie alebo integračné cesty, ako napríklad LDAP, SAML alebo prihlásenie do CMS.

Na stránke **Pomocník** správcu skontrolujte očakávané verzie MRBS a schémy.

## Vrátenie späť

Vrátenie zmien vyžaduje predchádzajúce aplikačné súbory aj kompatibilnú zálohu databázy. Obnovenie iba súborov môže ponechať starú aplikáciu pripojenú k novšej schéme.
