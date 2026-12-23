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

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Poznámky k vydaniu MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Relácie s cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Ak `$auth['session_cookie']['secret']` chýba, je prázdny alebo má pôvodnú predvolenú hodnotu, MRBS vygeneruje náhodný podpisový kľúč a uloží ho do databázy. Používatelia sa musia znova prihlásiť.
- Voľba `$auth['session_cookie']['include_ip']` už funguje. Pri predvolenej hodnote `true` si zmena IP adresy vyžiada nové prihlásenie. Hodnotu `false` zvoľte iba vtedy, ak časté zmeny adresy sťažujú prístup.

## 1.14.0 → 1.14.1 {#calendar-url}

**Import kalendára z URL**

Použite konečnú URL adresu s protokolom HTTP alebo HTTPS. Názov hostiteľa musí odkazovať len na verejné IP adresy a webový server sa k nemu musí pripojiť priamo. MRBS nesleduje presmerovania.

Kalendár z intranetu alebo súkromnej adresy stiahnite a importujte ako súbor.

## 1.13.x → 1.14.0

- Odstráňte z webového adresára staré kópie `checklang.php`. Spustite [`check_language.php`](../admin-guide/text-and-translations.md) na testovacej kópii. Prístup majú iba správcovia uvedení v `$auth['check_language_users']`.
- Metóda [`config`](../authentication/index.md) už neobsahuje vzorové účty. V súbore `config.inc.php` nastavte vlastných používateľov v `$auth['user']`.
- Prihlásenie do [LDAP](../authentication/ldap.md) pomocou hesla predvolene vyžaduje LDAPS alebo StartTLS. Ak StartTLS zlyhá, spojenie sa vždy odmietne.
- [POP3](../authentication/external.md#pop3) s USER/PASS predvolene vyžaduje šifrované spojenie.
- [SMTP](../admin-guide/email.md) s overením predvolene vyžaduje TLS. Ak je `$smtp_settings['secure']` prázdne, použije sa STARTTLS.

!!! warning

    Tieto výnimky nechajte vypnuté. Ich zapnutie môže odhaliť heslá pri prenose cez sieť.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Na obnovenie hesla pri `db` nastavte v `$url_base` úplnú verejnú adresu URL s protokolom, hostiteľom a cestou. Inak sa odkaz skryje a požiadavky sa presmerujú na prihlásenie.

```php
$url_base = "https://example.org/mrbs";
```

- Pre `ext` a `nw` zadajte argumenty s medzerami v poli. Reťazce sa delia podľa bielych znakov aj v úvodzovkách.
- Export CSV pridá pred text začínajúci znakom `=`, `+`, `-`, `@`, `TAB`, `CR` apostrof. Čísla zostanú nezmenené.
- Odstráňte `$clipped`. Mesačné zobrazenie stále používa `$clipped_month`.

[Externý program](../authentication/external.md) · [Vyhľadávanie a prehľady](../user-guide/search-and-reports.md)

## Nahraďte súbory aplikácie

Obsah `web/` nainštalujte do nového adresára. Pri prepísaní starého môžu zostať zastarané súbory.

Konkrétne:

- začať od nového `config.inc.php-sample`;
- preniesť požadované hodnoty zo starého `config.inc.php`;
- zámerne znova použiť vlastné témy a obsah často kladených otázok; a
- nenahrádzajte nové predvolené súbory starými kópiami.

## Aktualizácia databázy

Štandardná schéma zostáva vo verzii 82. Nespúšťajte znova inštalačné skripty.

MRBS aktualizuje podporované historické schémy automaticky pri prvom spustení aplikácie. Môže požadovať poverenia databázy s právami na zmenu tabuliek.

Ak bežný účet aplikácie nemôže meniť schému, použite vyhradený účet na aktualizáciu.

## Overenie

Overte hostiteľa a cestu v odkaze na obnovenie hesla. Rezervujte rovnakú miestnosť na rovnaký čas súčasne v dvoch reláciách. Uspeje iba jedna rezervácia.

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
