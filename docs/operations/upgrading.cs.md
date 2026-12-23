# Aktualizace

Aktualizaci MRBS plánujte jako změnu aplikace i databáze.

## Před upgradem

1. Přečtěte si poznámky k verzi pro každou překračovanou verzi.
2. Zálohujte databázi a ověřte, že ji lze obnovit.
3. Zálohujte `config.inc.php`, vlastní motivy, soubory s často kladenými dotazy na webu a další místní změny.
4. Zaznamenejte si aktuální PHP, databázi, ověřování a konfiguraci pošty.
5. Naplánujte okno údržby pro produkční systémy.

!!! warning

    Nepřepisujte stávající instalaci s předpokladem, že místní změny zůstanou zachovány. Porovnejte svou konfiguraci s novou ukázkou a znovu do ní přeneste záměrné úpravy.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Poznámky k vydání MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Relace s cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Pokud `$auth['session_cookie']['secret']` chybí, je prázdný nebo má původní výchozí hodnotu, MRBS vygeneruje náhodný podpisový klíč a uloží ho do databáze. Uživatelé se musí znovu přihlásit.
- Volba `$auth['session_cookie']['include_ip']` nyní funguje. Při výchozím nastavení `true` vyžaduje změna IP adresy nové přihlášení. Hodnotu `false` zvolte jen tehdy, pokud časté změny adresy komplikují přístup.

## 1.14.0 → 1.14.1 {#calendar-url}

**Import kalendáře z URL**

Použijte konečnou adresu URL s protokolem HTTP nebo HTTPS. Název hostitele musí odkazovat pouze na veřejné IP adresy a webový server se k němu musí připojit přímo. MRBS nesleduje přesměrování.

Kalendář z intranetu nebo soukromé adresy stáhněte a importujte jako soubor.

## 1.13.x → 1.14.0

- Odstraňte z webového adresáře staré kopie `checklang.php`. Spusťte [`check_language.php`](../admin-guide/text-and-translations.md) na testovací kopii. Přístup mají jen správci uvedení v `$auth['check_language_users']`.
- Metoda [`config`](../authentication/index.md) už neobsahuje ukázkové účty. V souboru `config.inc.php` nastavte vlastní uživatele v `$auth['user']`.
- Přihlášení k [LDAP](../authentication/ldap.md) pomocí hesla ve výchozím nastavení vyžaduje LDAPS nebo StartTLS. Při selhání StartTLS se připojení vždy odmítne.
- [POP3](../authentication/external.md#pop3) s USER/PASS ve výchozím nastavení vyžaduje šifrované spojení.
- [SMTP](../admin-guide/email.md) s ověřováním ve výchozím nastavení vyžaduje TLS. Je-li `$smtp_settings['secure']` prázdné, použije se STARTTLS.

!!! warning

    Nechte tyto výjimky vypnuté. Jejich zapnutí může odhalit hesla při přenosu po síti.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Pro obnovu hesla u `db` zadejte do `$url_base` úplnou veřejnou adresu URL včetně protokolu, hostitele a cesty. Jinak odkaz zmizí a žádosti se přesměrují na přihlášení.

```php
$url_base = "https://example.org/mrbs";
```

- Pro `ext` a `nw` předejte argumenty s mezerami v poli. Řetězce se dělí podle bílých znaků i uvnitř uvozovek.
- Export CSV přidává před text začínající znakem `=`, `+`, `-`, `@`, `TAB`, `CR` apostrof. Čísla se nemění.
- Odstraňte `$clipped`. Měsíční zobrazení stále používá `$clipped_month`.

[Externí program](../authentication/external.md) · [Vyhledávání a sestavy](../user-guide/search-and-reports.md)

## Nahraďte soubory aplikace

Obsah `web/` nainstalujte do nového adresáře. Při přepsání starého mohou zůstat zastaralé soubory.

Zejména:

- vycházejte z nového souboru `config.inc.php-sample`;
- přeneste potřebné hodnoty ze starého souboru `config.inc.php`;
- vědomě znovu použijte vlastní motivy a obsah často kladených dotazů;
- nenahrazujte nové výchozí soubory starými kopiemi.

## Upgrade databáze

Standardní schéma zůstává ve verzi 82. Nespouštějte znovu instalační skripty.

MRBS při prvním spuštění automaticky aktualizuje podporovaná starší databázová schémata. K tomu může potřebovat databázový účet s oprávněním měnit tabulky.

Pokud normální běhový účet nemůže změnit schéma, použijte vyhrazený účet pro upgrade.

## Ověření

V e-mailu pro obnovu hesla ověřte hostitele a cestu. Rezervujte tutéž místnost na stejný čas současně ve dvou relacích. Uspět má jen jedna rezervace.

Po upgradu otestujte:

- přihlášení a odhlášení;
- přístup správce;
- zobrazení dne, týdne a měsíce;
- vytváření, úpravu a odstraňování rezervací;
- opakované rezervace;
- schválení a registrace tam, kde je povolena;
- vyhledávání, sestavy a export;
- doručování e-mailem; a
- podpůrné služby a integrace, například LDAP, SAML nebo přihlášení přes CMS.

Jako správce zkontrolujte na stránce **Nápověda**, zda jsou uvedeny očekávané verze MRBS a databázového schématu.

## Návrat k předchozí verzi

Vrácení zpět vyžaduje soubory předchozí aplikace i kompatibilní zálohu databáze. Obnovení pouze souborů může nechat starou aplikaci připojenou k novějšímu schématu.
