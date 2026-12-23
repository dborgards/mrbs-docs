# Často kladené otázky

Tato stránka shrnuje opakující se dotazy z otevřených i uzavřených požadavků na podporu. Odpovědi byly ověřeny pro MRBS 1.14.2; starší postup zde není uveden jen proto, že se kdysi objevil v některém hlášení.

## Jak byly otázky vybrány

Kontrola zahrnovala hlášení s alespoň jedním z těchto štítků: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted` a `custom view help`.

K 26. červenci 2026 obsahoval samotný štítek `support request` 3 076 hlášení: 1 590 otevřených a 1 486 uzavřených. Mnohá z nich představují importované historické případy, jednorázové úpravy, požadavky na nové funkce nebo otázky bez potvrzené odpovědi. Níže jsou uvedeny pouze opakující se dotazy s odpovědí, která je stále použitelná pro verzi 1.14.2. Odkazy na hlášení dokládají původ informací, nenahrazují však aktuální referenční příručku konfigurace.

## Instalace a diagnostika

### Proč se mi zobrazuje prázdná stránka nebo HTTP 500?

Nejprve si přečtěte protokoly chyb webového serveru a PHP. Prázdná stránka je pouze viditelným příznakem; užitečná chyba je obvykle v protokolu. Poté zkontrolujte:

1. podporovanou verzi PHP a požadovaná rozšíření;
2. syntaxi souboru `config.inc.php` příkazem `php -l config.inc.php`;
3. připojení k databázi a odpovídající ovladač PDO;
4. oprávnění souborů a aktivní konfiguraci PHP;
5. zda neúspěšný požadavek dosáhne zamýšlené instalace MRBS.

V produkčním systému nezapínejte veřejné zobrazování chyb PHP a do hlášení nevkládejte přihlašovací údaje. Viz kapitola [Odstraňování problémů](../operations/troubleshooting.md). Původní [požadavek na podporu #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) neměl potvrzenou opravu specifickou pro produkt, proto je nutné nejprve vycházet z místních protokolů.

### Proč selže přihlášení k databázi na cPanelu nebo sdíleném hostingu?

Použijte přesný název databáze a uživatelské jméno vytvořené v ovládacím panelu hostingu. cPanel před ně často přidává název hostingového účtu. Ověřte také, že uživatel má k dané databázi potřebná oprávnění. Chyba `SQLSTATE[28000]` nebo „Access denied for user“ znamená problém s ověřením či oprávněním databázového účtu, nikoli chybu tabulek MRBS.

Hodnoty `$db_database`, `$db_login` a `$db_password` musí přesně odpovídat údajům v ovládacím panelu. Schéma načtěte až po úspěšném navázání připojení. Viz [hlášení #3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) a kapitola [Instalace](../getting-started/installation.md).

### Proč nemá změna konfigurace žádný účinek?

Ověřte, že jste upravili soubor `config.inc.php`, který skutečně načítá dané nasazení a web. Později přiřazené hodnoty přepisují dřívější. Nastavení existujících oblastí jsou uložena v databázi; změna souboru `areadefaults.inc.php` ovlivní pouze nově vytvořené oblasti. V režimu více webů zkontrolujte vybraný web a jeho konfiguraci. Nakonec případně vyprázdněte nebo restartujte mezipaměť opcode v prostředí PHP.

Viz [podrobný průvodce souborem config.inc.php](../admin-guide/config-file.md) a kapitola [Odstraňování problémů](../operations/troubleshooting.md).

## Přihlašování a LDAP

### Jak mohu vyžadovat, aby se uživatelé před zobrazením kalendáře přihlásili?

Nastavit:

```php
$auth['deny_public_access'] = true;
```

Zobrazení bez přihlášení otestujte v anonymním okně prohlížeče. Toto nastavení blokuje přístup k veřejnému kalendáři, neurčuje však metodu ověřování ani její konfiguraci. Viz [hlášení #3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) a kapitola [Uživatelé a oprávnění](../admin-guide/users-and-permissions.md).

### Proč MRBS hlásí, že chybí rozšíření LDAP pro PHP?

Nainstalujte nebo povolte rozšíření LDAP v prostředí PHP používaném webovým serverem a poté prostředí PHP restartujte. PHP pro příkazový řádek a webový server mohou načítat různé soubory `php.ini`; ověřte proto přímo webové prostředí a nespoléhejte pouze na výstup `php -m`. Přesný název balíčku i příkaz k restartu závisejí na operačním systému a způsobu instalace PHP.

Viz [hlášení #1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) a kapitola [Ověřování pomocí LDAP](../authentication/ldap.md).

### Jak najdu správné LDAP základní DN a uživatelské DN?

Strukturu adresáře neodvozujte z názvu organizace. Proveďte dotaz klientem LDAP, například `ldapsearch`, a použijte stejný server, režim TLS, základní DN, vyhledávací účet a atribut uživatelského jména jako MRBS. Active Directory často používá `sAMAccountName` a OpenLDAP atribut `uid`, rozhodující je však skutečné schéma vašeho adresáře.

Vyhledávací účet testujte odděleně od přihlášení koncového uživatele a jeho heslo nikdy nezveřejňujte. Nesprávné DN bylo hlavní příčinou v [hlášení #1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083).

### Jak může být přístup LDAP omezen na skupinu?

Pomocí `$ldap_filter` určete, kteří uživatelé adresáře smějí přistupovat k MRBS. V Active Directory, kde je členství uloženo v objektu uživatele, může filtr pracovat s atributem `memberof`. U adresářů typu OpenLDAP, kde je členství uloženo v objektech skupin, nastavte `$ldap_filter_base_dn`, `$ldap_filter_user_attr` a odpovídající `$ldap_filter`.

Použijte přesné DN a názvy atributů z adresáře, otestujte povolený i odmítnutý účet a ověřte chování vnořených skupin. Tyto přístupové filtry jsou nezávislé na `$ldap_admin_group_dn`, které určuje správce MRBS. Viz [hlášení #2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) a kapitola [Ověřování pomocí LDAP](../authentication/ldap.md).

### LDAP přihlášení funguje; proč uživatel není správcem MRBS?

Je-li nastaveno `$ldap_admin_group_dn`, MRBS používá tuto skupinu místo `$auth['admin']`. Ověřte:

- celá skupina DN;
- `$ldap_group_member_attrib` — `memberof` standardně;
- že vyhledávací identita LDAP může číst atributy členství uživatele; a
- zda adresář vrátí přímé nebo vnořené členství.

Diagnostiku LDAP zapínejte jen dočasně v chráněném testovacím prostředí a poté ji opět vypněte. V [hlášení #3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943) neměl vyhledávací účet zpočátku oprávnění číst potřebné údaje o skupině.

### Proč může LDAP po aktualizaci MRBS selhat, přestože ověření hesla funguje?

Aktuální MRBS může potřebovat vyhledat DN uživatele a atributy, jako je zobrazované jméno nebo e-mail. Pokud není anonymní vyhledávání dostupné, nakonfigurujte:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Vyhledávacímu účtu udělte pouze nezbytná oprávnění ke čtení. Jeho heslo uchovávejte mimo kořenový adresář webu a načítejte je z chráněného konfiguračního souboru. Viz [hlášení #3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### Může MRBS prohledávat více než jeden adresář LDAP?

Ano. Řada nastavení LDAP, včetně `$ldap_host`, `$ldap_port`, `$ldap_base_dn` a vyhledávacích atributů, může být zadána jako pole. Pokud jedno takové nastavení použijete jako pole, musejí mít všechna nastavení podporující pole stejný počet prvků — jeden pro každý adresář.

Pro každý adresář LDAP otestujte přihlášení, načítání atributů, přístupové filtry a přiřazení role správce. Viz [hlášení #3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) a část LDAP v souboru `systemdefaults.inc.php`.

## Rezervace, místnosti a oprávnění

### Proč vlastní pole funguje pro jednu rezervaci, ale selhává u série?

Každý vlastní sloupec rezervace musí existovat v tabulkách `entry` i `repeat` se stejným názvem, typem, délkou, možností hodnoty NULL a výchozí hodnotou. Oba sloupce považujte za jedinou změnu schématu.

Viz [hlášení #3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) a kapitola [Vlastní pole](../admin-guide/custom-fields.md).

### Zabrání kapacita místnosti rezervaci pro příliš mnoho účastníků?

Ne. Hodnota `capacity` je pouze zobrazovaný údaj o místnosti; MRBS ji automaticky neporovnává s počtem účastníků rezervace. Potřebujete-li toto pravidlo vynucovat, přidejte do tabulek `entry` a `repeat` shodné vlastní pole pro počet účastníků a implementujte kontrolu na straně serveru. Samotná kontrola v prohlížeči nestačí.

Je-li povoleno přihlašování účastníků, kapacita události omezuje počet přihlášek k dané události; automaticky však nevybere místnost odpovídající velikosti. Viz [hlášení #1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Oblasti a místnosti](../admin-guide/areas-and-rooms.md) a [Vlastní pole](../admin-guide/custom-fields.md).

### Může jedna oblast využívat 30minutové sloty ráno a 15minutové sloty později?

Standardní konfigurace oblasti to neumožňuje. Každá oblast má jediné časové rozlišení. Použijte nejmenší potřebný interval pro celý den, nebo vytvořte samostatné oblasti, pokud to uspořádání zdrojů a provoz dovolují. Proměnlivé časové rozlišení vyžaduje vlastní úpravu kódu, kterou budete muset dlouhodobě udržovat.

Viz [hlášení #4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Proč tvůrce rezervace nevidí Upravit nebo Smazat?

V části **Místnosti** zkontrolujte pravidla rezervací pro danou oblast. Omezení předstihu pro úpravy a pravidla pro minulé rezervace mohou tlačítka skrýt i autorovi rezervace. Ověřte také identitu přihlášeného uživatele, vlastnictví rezervace, roli správce a to, zda jde o jednotlivý výskyt, nebo celou sérii.

Změna souboru `areadefaults.inc.php` stávající oblast neaktualizuje. Viz [hlášení #3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) a kapitola [Pravidla rezervací](../admin-guide/booking-policies.md).

### Zůstanou místnosti vybrané v rezervaci více místností trvale propojeny?

Ne. MRBS vytvoří samostatné záznamy rezervací. Když později jeden z nich upravíte nebo odstraníte, ostatní netvoří trvale propojenou skupinu. Nevkládejte automaticky seznam všech vybraných místností do popisu každé rezervace, pokud instalace tento seznam současně neudržuje při vytváření, úpravách a odstraňování.

Viz [hlášení #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Mohu přidat další úrovně přístupu nebo udělit vlastní roli pouze přístup k přehledům?

Standardní MRBS používá úrovně přístupu 0, 1 a 2. Další číselné role a oprávnění omezená na určité stránky vyžadují vlastní úpravu autorizace, testy a kontrolu po každé aktualizaci. Záplata ze starého hlášení není podporovanou konfigurační volbou.

Pokud to požadavek splní, dejte přednost standardnímu delegování správy oblastí či místností a veřejným sestavám s úzce omezeným seznamem povolených položek. Viz [hlášení #3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) a kapitola [Uživatelé a oprávnění](../admin-guide/users-and-permissions.md).

## E-mail, jazyk a čas

### Proč ladění e-mailu hlásí „No recipients“?

Povolte alespoň jednu roli zamýšleného příjemce:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Pro první možnost nastavte `$mail_settings['recipients']`. U správců oblastí a místností udržujte v MRBS aktuální e-mailové adresy. Má-li být upozorněn uživatel ověřovaný přes LDAP, musí mít MRBS přístup k jeho správně namapovanému e-mailovému atributu. Vytvoření, změnu a odstranění rezervace poté otestujte samostatně.

Viz [hlášení #3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) a kapitola [E-mailová oznámení](../admin-guide/email.md).

### Může MRBS pět minut před začátkem rezervace poslat e-mail tomu, kdo ji vytvořil?

Ne. MRBS 1.14.2 může při vytvoření, změně nebo smazání rezervace [poslat e-mailové oznámení](../admin-guide/email.md). Volba `$mail_settings['booker']` zahrne mezi příjemce autora rezervace, ale nenaplánuje připomínku před začátkem. Nastavení `$reminders_enabled` a `$reminder_interval` určují, zda a jak často mohou uživatelé správcům připomínat rezervace čekající na schválení.

U rezervací se stanovenou hodinou začátku může vlastní úloha cron každou minutu kontrolovat nadcházející rezervace. Každý termín v sérii zpracujte zvlášť. Jakmile poštovní služba zprávu přijme, uložte ID záznamu a čas začátku odděleně od pole `reminded`, které MRBS používá při schvalování.

Chcete-li uvolnit nevyužité místnosti, přidejte do zprávy odkaz na konkrétní termín a ponechte dost času na zrušení podle [pravidel rezervací pro danou oblast](../admin-guide/booking-policies.md).

Viz [hlášení #4101](https://github.com/meeting-room-booking-system/mrbs-code/issues/4101) a [hlášení #2463](https://github.com/meeting-room-booking-system/mrbs-code/issues/2463). Vyhledávání e-mailových adres přes LDAP popisuje [hlášení #3434](https://github.com/meeting-room-booking-system/mrbs-code/issues/3434).

### Jakou hodnotu mám použít pro `$override_locale`?

Použijte jazykovou značku BCP 47, například `en`, `en-GB`, `de`, `fr` nebo `es`, nikoli řetězec národního prostředí operačního systému. Server přesto musí obsahovat odpovídající data národního prostředí. Na unixových systémech vypíše nainstalovaná prostředí příkaz `locale -a`.

Chcete-li použít automatický výběr MRBS, ponechte `$override_locale` prázdné. Viz [hlášení #3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) a kapitola [Texty a překlady](../admin-guide/text-and-translations.md).

### Proč se špatně zobrazují časy přesně o jednu hodinu?

V uvedeném pořadí zkontrolujte:

1. časové pásmo místnosti a oblasti;
2. globální `$timezone`;
3. PHP časové pásmo a datový balíček časového pásma;
4. přechod dotčeného data na letní čas; a
5. zda je chybné uložené časové razítko nebo pouze jeho zobrazení.

Použijte pásmo IANA jako `Europe/Berlin`. Volba `$force_strftime` mění pouze formát data.

[Odstraňování problémů](../operations/troubleshooting.md) · [`web/systemdefaults.inc.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/systemdefaults.inc.php)

### Jak přizpůsobím nebo přeložím stránku nápovědy a text rozhraní?

Stránka nápovědy v aplikaci se načítá z adresáře `web/site_faq/`. Španělština například používá soubor `site_faq_es.html`; má-li být jazyk zvolen výslovně, nastavte `$faqfilelang = 'es'`. Pro každý podporovaný jazyk udržujte úplný přeložený soubor.

Pro krátké změny rozhraní použijte `$vocab_override[LANG][TOKEN]` v `config.inc.php` místo úpravy `web/lang/lang.*`. Vlastní databázová pole používají tokeny, jako je `entry.catering`.

Viz [hlášení #2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) a kapitola [Texty a překlady](../admin-guide/text-and-translations.md).

## Sestavy, více webů a vlastní úpravy

### Jak může naplánovaná úloha exportovat sestavu nebo data iCalendar?

Sestavy načítané požadavkem GET bez přihlášení jsou ve výchozím nastavení vypnuty. Pokud lze údaje tímto způsobem bezpečně zpřístupnit, funkci zapněte vědomě a omezte ji pomocí:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Použijte obtížně uhodnutelný klíč, co nejužší seznam povolených oblastí a místností, HTTPS a chráněný plánovač úloh. Přesný výstup otestujte bez přihlášení. Adresa URL sestavy je ve skutečnosti přístupovým údajem a může uniknout prostřednictvím protokolů nebo historie prohlížeče.

Viz [hlášení #3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) a kapitola [Vyhledávání a sestavy](../user-guide/search-and-reports.md).

### Může více webů MRBS sdílet jednu sadu tabulek?

Ne, pokud jejich rezervace a nastavení musí být oddělené. Každý web potřebuje své vlastní tabulky MRBS, buď v samostatné databázi, nebo s jedinečným `$db_tbl_prefix` ve sdílené databázi. Kód lze sdílet, ale sady tabulek se nesmí překrývat.

Tabulky každého webu vytvořte pomocí skriptů schématu MRBS a důsledně používejte jeho předponu. Viz [hlášení #3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) a kapitola [Provoz více webů](../operations/multisite.md).

### Je každé požadované zobrazení nebo motiv dostupné prostřednictvím konfigurace?

Ne. Požadavky jako přidání dalšího textu místnosti do určitého zobrazení kalendáře, propojení jinak nezávislých rezervací, doplnění úrovní přístupu nebo zásadní změna motivu mohou vyžadovat úpravu kódu. Než použijete záplatu z požadavku na podporu:

- zkontrolujte, zda 1.14.2 již má bod nastavení nebo rozšíření;
- udržujte změnu mimo generované soubory a soubory třetích stran;
- přidejte testy vytváření, úprav, odstraňování, soukromí a oprávnění;
- zdokumentujte vlastní úpravu pro příští aktualizaci.

Příklady zahrnují [problém s vlastním zobrazením #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) a [žádost o téma #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).
