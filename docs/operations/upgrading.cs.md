# Upgrade

Naplánujte upgrade MRBS jako změnu aplikace a databáze.

## Před upgradem

1. Přečtěte si poznámky k verzi pro každou překračovanou verzi.
2. Zálohujte databázi a ověřte, že ji lze obnovit.
3. Zálohujte `config.inc.php`, vlastní motivy, soubory s často kladenými dotazy na webu a další místní změny.
4. Zaznamenejte si aktuální PHP, databázi, ověřování a konfiguraci pošty.
5. Naplánujte okno údržby pro produkční systémy.

!!! warning

    Nepřepisujte instalaci a předpokládejte, že místní změny přetrvají. Porovnejte svou konfiguraci s novým vzorem a znovu použijte záměrná přepsání.

## Nahraďte soubory aplikace

Nainstalujte čistou kopii nového vydání. Přenášejte soubory specifické pro web, nikoli soubory starých aplikací.

Zejména:

- začít od nového `config.inc.php-sample`;
- přenést požadované hodnoty ze starého `config.inc.php`;
- záměrně znovu použít vlastní témata a obsah častých dotazů; a
- nenahrazujte nové výchozí soubory starými kopiemi.

## Upgrade databáze

MRBS upgrady podporovaných historických schémat automaticky při prvním spuštění aplikace. Může vyžadovat pověření databáze s právy ke změně tabulek.

Pokud normální běhový účet nemůže změnit schéma, použijte vyhrazený účet pro upgrade.

## Ověření

Po upgradu otestujte:

- přihlášení a odhlášení;
- administrátorský přístup;
- zobrazení dne, týdne a měsíce;
- vytvářet, upravovat a mazat;
- opakované rezervace;
- schválení a registrace tam, kde je povolena;
- vyhledávání, zprávy a export;
- doručování e-mailem; a
- pozadí nebo integrační cesty, jako je LDAP, SAML nebo přihlášení do CMS.

Na stránce **Help** správce zkontrolujte očekávané verze MRBS a schématu.

## Vrátit zpět

Vrácení zpět vyžaduje soubory předchozí aplikace i kompatibilní zálohu databáze. Obnovení pouze souborů může nechat starou aplikaci připojenou k novějšímu schématu.