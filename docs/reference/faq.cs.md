# Často kladené otázky

Tento FAQ zhušťuje opakující se otázky z otevřených a uzavřených problémů podpory MRBS. Odpovědi byly zkontrolovány podle MRBS 1.12.2; staré řešení není zahrnuto pouze proto, že se jednou objevilo v problému.

## Jak byl vybrán tento FAQ

Recenze se týkala problémů s alespoň jedním z těchto štítků: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, a `custom view help`.

Dne 26. července 2026 obsahoval samotný štítek `support request` 3 076 vydání: 1 590 otevřených a 1 486 uzavřených. Mnohé z nich jsou importované historické případy, jednorázové úpravy, požadavky na funkce nebo otázky bez potvrzené odpovědi. Níže jsou uvedeny pouze opakující se otázky s odpovědí, která je stále užitečná pro 1.12.2. Odkazy na vydání poskytují původ, nikoli náhradu za aktuální konfigurační odkaz.

## Instalace a diagnostika

### Proč se mi zobrazuje prázdná stránka nebo HTTP 500?

Nejprve si přečtěte protokoly chyb webového serveru a PHP. Prázdná stránka je pouze viditelným příznakem; užitečná chyba je obvykle v protokolu. Poté zkontrolujte:

1. podporovaná verze PHP a požadovaná rozšíření;
2. `config.inc.php` s `php -l config.inc.php`;
3. konektivita databáze a odpovídající ovladač PDO;
4. oprávnění k souboru a aktivní konfiguraci PHP; a
5. zda neúspěšný požadavek dosáhne zamýšlené instalace MRBS.

Nepovolujte veřejné zobrazení chyb PHP v produkčním systému a nevkládejte přihlašovací údaje do problému. Viz [Odstraňování problémů](../operations/troubleshooting.md). Původní [podpůrný případ #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) neměl žádnou potvrzenou opravu specifickou pro produkt, a proto tato odpověď začíná důkazy z místních protokolů.

### Proč selže přihlášení k databázi na cPanelu nebo sdíleném hostingu?

Použijte přesnou databázi a uživatelské jméno vytvořené ovládacím panelem hostingu. cPanel často předponuje oběma jménem hostitelského účtu. Také ověřte, zda má uživatel oprávnění k této databázi. `SQLSTATE[28000]` nebo „Přístup odepřen uživateli“ je chyba ověření databáze nebo udělení, nikoli chyba tabulky MRBS.

Udržujte `$db_database`, `$db_login` a `$db_password` konzistentní s hodnotami na ovládacím panelu. Vytvořte schéma až po úspěšném připojení. Viz [vydání #3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) a [Instalace](../getting-started/installation.md).

### Proč nemá změna konfigurace žádný účinek?

Zkontrolujte, zda jste upravili `config.inc.php` načtené tímto nasazením a webem. Hodnoty přiřazené později přepíší dřívější. Nastavení uložená pro existující oblasti jsou aktivní v databázi; změna `areadefaults.inc.php` změní výchozí hodnoty pouze pro nové oblasti. V režimu více míst potvrďte vybrané místo a jeho konfiguraci. Nakonec vymažte nebo restartujte PHP mezipaměť operačních kódů, pokud je to možné.

Viz [config.inc.php do hloubky](../admin-guide/config-file.md) a [Odstraňování problémů](../operations/troubleshooting.md).

## Přihlaste se a LDAP

### Jak mohu vyžadovat, aby se uživatelé před zobrazením kalendáře přihlásili?

Nastavit:

```php
$auth['deny_public_access'] = true;
```

Otestujte zobrazení bez přihlášení v soukromém okně prohlížeče. Toto nastavení blokuje přístup k veřejnému kalendáři; nevybírá ani nekonfiguruje backend ověřování. Viz [vydání #3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) a [Uživatelé a oprávnění](../admin-guide/users-and-permissions.md).

### Proč MRBS říká, že chybí přípona PHP LDAP?

Nainstalujte nebo povolte rozšíření LDAP pro běhové prostředí PHP používané webovým serverem, pak restartujte běhové prostředí. Příkazový řádek PHP a webový server PHP mohou načítat různé soubory `php.ini`, takže raději ověřte běhové prostředí webu, než se spoléhat pouze na `php -m`. Přesný název balíčku a příkaz restart závisí na operačním systému a instalaci PHP.

Viz [vydání #1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) a [LDAP ověření](../authentication/ldap.md).

### Jak najdu správné LDAP základní DN a uživatelské DN?

Neodvozujte strom adresářů z názvu organizace. Dotazujte se pomocí klienta LDAP, jako je `ldapsearch`, pomocí stejného serveru, režimu TLS, základního DN, identity vyhledávání a atributu uživatelského jména, které použije MRBS. Active Directory běžně používá `sAMAccountName`; OpenLDAP běžně používá `uid`, ale směrodatné je adresářové schéma.

Testujte identitu vyhledávání odděleně od vazby koncového uživatele a nikdy nepublikujte hesla vazby. Nesprávné DN bylo hlavní příčinou v [vydání #1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083).

### Jak může být přístup LDAP omezen na skupinu?

Použijte `$ldap_filter` k rozhodnutí, ke kterému adresáři mohou uživatelé přistupovat MRBS. Pro rozložení Active Directory, kde je členství uloženo v objektu uživatele, může filtr odpovídat `memberof`. Pro rozvržení ve stylu OpenLDAP, kde je členství uloženo na skupinových objektech, nakonfigurujte `$ldap_filter_base_dn`, `$ldap_filter_user_attr` a odpovídající `$ldap_filter`.

Použijte přesné DN a názvy atributů z adresáře, otestujte povolený a odmítnutý účet a ověřte, jak se chovají vnořené skupiny. Tyto přístupové filtry jsou oddělené od `$ldap_admin_group_dn`, které identifikuje MRBS administrátory. Viz [vydání #2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) a [LDAP ověření](../authentication/ldap.md).

### LDAP přihlášení funguje; proč uživatel není správcem MRBS?

Když je nastaveno `$ldap_admin_group_dn`, MRBS používá tuto skupinu místo `$auth['admin']`. Potvrdit:

- celá skupina DN;
- `$ldap_group_member_attrib` — `memberof` standardně;
- že vyhledávací identita LDAP může číst atributy členství uživatele; a
- zda adresář vrátí přímé nebo vnořené členství.

Dočasně povolte diagnostiku LDAP pouze v chráněném testovacím prostředí a poté je odstraňte. V [vydání #3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943) nemohla vyhledávací identita zpočátku přečíst požadované informace o skupině.

### Proč může LDAP selhat po upgradu MRBS, ačkoli vazba hesla funguje?

Aktuální MRBS může potřebovat vyhledat DN uživatele a atributy, jako je zobrazované jméno nebo e-mail. Pokud není anonymní vyhledávání dostupné, nakonfigurujte:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Dejte vyhledávací identitě pouze oprávnění ke čtení, která potřebuje. Uchovávejte jeho heslo mimo kořen dokumentu a zahrňte ho z chráněného konfiguračního souboru. Viz [vydání #3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### Může MRBS prohledávat více než jeden LDAP adresář?

Ano. Mnoho nastavení LDAP, včetně `$ldap_host`, `$ldap_port`, `$ldap_base_dn` a vyhledávacích atributů, mohou být pole. Pokud je jeden parametr schopný pole LDAP pole, každý parametr schopný pole musí mít stejný počet prvků, jeden na adresář.

Otestujte přihlášení, vyhledávání atributů, přístupové filtry a mapování správce pro každý adresář. Viz [vydání #3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) a část LDAP v `systemdefaults.inc.php`.

## Rezervace, pokoje a oprávnění

### Proč vlastní rezervační pole funguje pro jednu rezervaci, ale selhává u série?

Každý sloupec vlastní rezervace musí existovat v tabulkách `entry` a `repeat` se stejným názvem, typem, délkou, možností null a výchozím nastavením. Považujte oba sloupce za jednu změnu schématu.

Viz [vydání #3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) a [Vlastní pole](../admin-guide/custom-fields.md).

### Zabraňuje kapacita pokoje rezervaci s příliš velkým počtem účastníků?

Ne. Hodnota místnosti `capacity` jsou metadata místnosti zobrazená pomocí MRBS; není automaticky porovnáván s počtem účastníků rezervace. Pokud web musí toto pravidlo vynutit, přidejte identické vlastní pole počtu účastníků k `entry` a `repeat`, poté implementujte a udržujte ověření na straně serveru. Samotné ověření na straně klienta nestačí.

Pokud je registrace povolena, její kapacita události řídí registraci pro tuto událost; nevybere automaticky vhodnou velikost místnosti. Viz [vydání #1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Oblasti a místnosti](../admin-guide/areas-and-rooms.md) a [Vlastní pole](../admin-guide/custom-fields.md).

### Může jedna oblast využívat 30minutové sloty ráno a 15minutové sloty později?

Ne prostřednictvím standardní konfigurace oblasti. Oblast má jednorázové rozlišení. Použijte nejmenší požadované rozlišení na celý den nebo vytvořte samostatné oblasti, pokud to zdroje a provozní model dovolí. Časově závislé rozlišení vyžaduje udržované přizpůsobení kódu.

Viz [vydání #4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Proč tvůrce rezervace nevidí Upravit nebo Smazat?

Podívejte se na zásady rezervace stávající oblasti prostřednictvím **Místnosti**. Předběžné/budoucí limity úprav a pravidla pro minulé rezervace mohou tyto akce odstranit i od tvůrce. Potvrďte také přihlášenou identitu, vlastnictví, stav správce a zda se jedná o jeden výskyt nebo sérii.

Změna `areadefaults.inc.php` neaktualizuje existující oblast. Viz [vydání #3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) a [Zásady rezervace](../admin-guide/booking-policies.md).

### Jsou pokoje vybrané v rezervaci pro více místností trvale propojeny?

č. MRBS vytváří samostatné položky rezervace. Pokud je jedna později upravena nebo odstraněna, ostatní nebudou trvale propojenou skupinou. Nekopírujte vygenerovaný seznam všech vybraných místností do každého popisu, pokud web také tento seznam neuchovává během operací vytváření, úprav a odstraňování.

Viz [vydání #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Mohu přidat další úrovně přístupu nebo udělit vlastní roli pouze přístup k přehledům?

Standard MRBS používá úrovně přístupu 0, 1 a 2. Další číselné role a oprávnění specifická pro stránky vyžadují přizpůsobení místní autorizace, testy a kontrolu po každém upgradu. Oprava ze starého problému není podporovanou možností konfigurace.

Upřednostňujte standardní delegování oblasti/místnosti a veřejné zprávy s úzkými seznamy povolených, pokud splňují požadavek. Viz [vydání #3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) a [Uživatelé a oprávnění](../admin-guide/users-and-permissions.md).

## E-mail, jazyk a čas

### Proč ladění e-mailů hlásí „Žádní příjemci“?

Povolit alespoň jednu roli zamýšleného příjemce:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Pro první možnost nastavte `$mail_settings['recipients']`. Pro správce oblastí a místností udržujte jejich e-mailové adresy v MRBS. LDAP uživatelé potřebují čitelný a správně namapovaný atribut e-mailu, když je rezervující upozorněn. Poté otestujte vytváření, úpravy a odstraňování událostí samostatně.

Viz [vydání #3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) a [Upozornění e-mailem](../admin-guide/email.md).

### Jakou hodnotu mám použít pro `$override_locale`?

Použijte značku jazyka BCP 47, jako je `en`, `en-GB`, `de`, `fr` nebo `es`, nikoli řetězec národního prostředí operačního systému. Server musí mít stále vhodná data o lokalitě. Na systémech podobných Unixu `locale -a` zobrazuje nainstalované lokality.

Chcete-li použít automatický výběr MRBS, nechte `$override_locale` prázdné. Viz [vydání #3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) a [Texty a překlady](../admin-guide/text-and-translations.md).

### Proč se špatně zobrazují časy přesně o jednu hodinu?

Zkontrolujte, v pořadí:

1. časové pásmo místnosti a oblasti;
2. globální `$timezone`;
3. PHP časové pásmo a datový balíček časového pásma;
4. přechod dotčeného data na letní čas; a
5. zda je chybné uložené časové razítko nebo pouze jeho zobrazení.

Použijte časové pásmo IANA, například `Europe/Berlin`, nikoli pevný offset UTC. Staré problémy zmiňují zástupná řešení formátování pro konkrétní verzi; `$force_strftime` není nastavení v MRBS 1.12.2 a nesmí být zkopírováno z [vydání #3967](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967). Viz [Odstraňování problémů](../operations/troubleshooting.md).

### Jak přizpůsobím nebo přeložím stránku nápovědy a text rozhraní?

Stránka nápovědy v aplikaci se načítá z `web/site_faq/`. Například španělština používá `site_faq_es.html`; nastavte `$faqfilelang = 'es'`, když musí být jazyk vybrán explicitně. Uschovejte si úplný přeložený soubor pro každý podporovaný jazyk.

Pro krátké změny rozhraní použijte `$vocab_override[LANG][TOKEN]` v `config.inc.php` místo úpravy `web/lang/lang.*`. Vlastní databázová pole používají tokeny, jako je `entry.catering`.

Viz [vydání #2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) a [Texty a překlady](../admin-guide/text-and-translations.md).

## Reporty, multisite a přizpůsobení

### Jak může naplánovaná úloha exportovat sestavu nebo data iCalendar?

Neověřené přehledy GET jsou ve výchozím nastavení zakázány. Pokud mohou být informace vystaveny tímto způsobem, povolte je záměrně a omezte je pomocí:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Použijte neuhádnutelný klíč, úzký seznam povolených oblastí/místností, HTTPS a chráněný plánovač. Otestujte přesný výstup bez přihlášení. Adresa URL sestavy je ve skutečnosti pověření a může unikat prostřednictvím protokolů nebo historie.

Viz [vydání #3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) a [Vyhledávání a zprávy](../user-guide/search-and-reports.md).

### Může více stránek MRBS sdílet jednu sadu tabulek?

Ne, pokud jejich rezervace a nastavení musí být oddělené. Každý web potřebuje své vlastní tabulky MRBS, buď v samostatné databázi, nebo s jedinečným `$db_tbl_prefix` ve sdílené databázi. Kód lze sdílet, ale sady tabulek se nesmí překrývat.

Vytvořte tabulky každého webu pomocí skriptů schématu MRBS a konzistentně aplikujte jeho předponu. Viz [vydání #3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) a [Multisite](../operations/multisite.md).

### Je každé požadované zobrazení nebo motiv dostupné prostřednictvím konfigurace?

Ne. Požadavky jako vložení dalšího textu místnosti do konkrétního rozvrhu kalendáře, propojení jinak nezávislých rezervací, přidání úrovní přístupu nebo nahrazení architektury motivu mohou vyžadovat změny kódu. Před použitím opravy z problému podpory:

- zkontrolujte, zda 1.12.2 již má bod nastavení nebo rozšíření;
- ponechat změnu mimo generované soubory a soubory dodavatele;
- přidat testy pro vytváření, úpravy, mazání, soukromí a oprávnění; a
- zaznamenejte přizpůsobení pro příští upgrade.

Příklady zahrnují [problém s vlastním zobrazením #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) a [žádost o téma #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).