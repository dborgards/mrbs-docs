# Nadgradnja

Nadgradnjo MRBS obravnavajte kot spremembo aplikacije in podatkovne zbirke.

## Pred nadgradnjo

1. Preberite opombe ob izdaji za vsako prečkano različico.
2. Varnostno kopirajte bazo podatkov in preverite, ali jo je mogoče obnoviti.
3. Varnostno kopirajte `config.inc.php`, teme po meri, datoteke s pogostimi vprašanji in druge lokalne spremembe.
4. Zabeležite trenutno konfiguracijo PHP, baze podatkov, preverjanja pristnosti in pošte.
5. Načrtujte obdobje vzdrževanja za proizvodne sisteme.

!!! warning

    Ne prepišite namestitve in predvidevajte, da bodo lokalne spremembe preživele. Primerjajte svojo konfiguracijo z novim vzorcem in znova uveljavite namerne preglasitve.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS Opombe ob izdaji 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Seje s piškotki](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Če `$auth['session_cookie']['secret']` manjka, je prazen ali ima staro privzeto vrednost, MRBS ustvari naključen podpisni ključ in ga shrani v zbirko podatkov. Uporabniki se morajo znova prijaviti.
- Nastavitev `$auth['session_cookie']['include_ip']` zdaj deluje. Pri privzeti vrednosti `true` sprememba naslova IP zahteva ponovno prijavo. Izberite `false` le, če pogoste spremembe naslova ovirajo dostop.

## 1.14.0 → 1.14.1 {#calendar-url}

**Uvoz koledarja prek naslova URL**

Uporabite končni naslov URL s protokolom HTTP ali HTTPS. Ime gostitelja mora kazati le na javne naslove IP, spletni strežnik pa mora imeti neposreden dostop do gostitelja. MRBS ne sledi preusmeritvam.

Koledar iz intraneta ali z zasebnega naslova prenesite in uvozite kot datoteko.

## 1.13.x → 1.14.0

- Iz spletnega imenika odstranite stare kopije datoteke `checklang.php`. Zaženite [`check_language.php`](../admin-guide/text-and-translations.md) na preizkusni kopiji. Dostop imajo samo skrbniki na seznamu `$auth['check_language_users']`.
- Metoda [`config`](../authentication/index.md) ne vključuje več vzorčnih računov. V datoteki `config.inc.php` vnesite svoje uporabnike v `$auth['user']`.
- Prijava v [LDAP](../authentication/ldap.md) z geslom privzeto zahteva LDAPS ali StartTLS. Če StartTLS ne uspe, se povezava vedno zavrne.
- [POP3](../authentication/external.md#pop3) z USER/PASS privzeto zahteva šifrirano povezavo.
- [SMTP](../admin-guide/email.md) s preverjanjem pristnosti privzeto zahteva TLS. Če je `$smtp_settings['secure']` prazen, se uporabi STARTTLS.

!!! warning

    Te izjeme pustite izklopljene. Če jih vklopite, se lahko gesla razkrijejo v omrežju.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Za ponastavitev gesla pri `db` v `$url_base` vnesite celoten javni URL s protokolom, gostiteljem in potjo. Sicer se povezava skrije, zahteve pa se preusmerijo na prijavo.

```php
$url_base = "https://example.org/mrbs";
```

- Pri `ext` in `nw` argumente s presledki podajte v polju. Nizi se razdelijo pri presledkih tudi znotraj narekovajev.
- Izvoz CSV pred besedilo, ki se začne z znakom `=`, `+`, `-`, `@`, `TAB`, `CR`, doda opuščaj. Števila se ne spremenijo.
- Odstranite `$clipped`. Mesečni pogled še vedno uporablja `$clipped_month`.

[Zunanji program](../authentication/external.md) · [Iskanje in poročila](../user-guide/search-and-reports.md)

## Zamenjajte datoteke aplikacij

Vsebino `web/` namestite v nov imenik. Če prepišete starega, lahko v njem ostanejo zastarele datoteke.

Zlasti:

- začnite z novim `config.inc.php-sample`;
- prenesite zahtevane vrednosti iz starega `config.inc.php`;
- namenoma ponovno uporabite teme po meri in vsebino pogostih vprašanj; in
- ne zamenjajte novih privzetih datotek s starimi kopijami.

## Nadgradnja baze podatkov

Standardna shema ostaja pri različici 82. Namestitvenih skriptov ne izvajajte znova.

MRBS samodejno nadgradi podprte zgodovinske sheme, ko se aplikacija prvič zažene. Zahteva lahko poverilnice baze podatkov s pravicami do spreminjanja tabel.

Če običajni račun za čas izvajanja ne more spremeniti sheme, uporabite namenski račun za nadgradnjo.

## Preverjanje

Preverite gostitelja in pot v povezavi za ponastavitev gesla. V dveh sejah sočasno rezervirajte isto sobo za isti termin. Uspeti sme le ena rezervacija.

Po nadgradnji preizkusite:

- prijava in odjava;
- skrbniški dostop;
- dnevni, tedenski in mesečni pogledi;
- ustvarjanje, urejanje in brisanje;
- ponavljajoče se rezervacije;
- odobritev in registracija, kjer sta omogočeni;
- iskanje, poročila in izvoz;
- dostava elektronske pošte; in
- postopke preverjanja pristnosti ali povezovanja, kot so LDAP, SAML ali prijava prek CMS.

Preverite skrbniško stran **Help** za pričakovane različice MRBS in sheme.

## Povratek nazaj

Povrnitev zahteva tako prejšnje aplikacije kot tudi združljivo varnostno kopijo baze podatkov. Če obnovite samo datoteke, lahko ostane stara aplikacija povezana z novejšo shemo.
