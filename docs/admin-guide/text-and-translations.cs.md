# Texty a překlady

MRBS odděluje slovník aplikace, texty konkrétní instalace, stránky nápovědy a tuto příručku MkDocs. Změnu proveďte ve správné vrstvě, aby ji bylo možné zachovat při aktualizacích.

| Úkol | Správné umístění |
| --- | --- |
| Přejmenujte štítek pro jednu instalaci | `$vocab_override` v `config.inc.php` |
| Přidejte nebo vylepšete jazyk uživatelského rozhraní MRBS | `web/lang/lang.<language>` |
| Přeložte nebo přizpůsobte stránku nápovědy v aplikaci | `web/site_faq/site_faq_<language>.html` |
| Přeložte tuto příručku | Soubor s jazykovou příponou v adresáři `docs/` |

## Změna textu pro jednu instalaci

Dodávaný jazykový soubor neupravujte jen kvůli přejmenování položky „Místnosti“ nebo změně názvu webu. Najděte token v souboru `web/lang/lang.en` a změňte jej v konfiguraci:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Pořadí indexů je vždy jazyk a potom token: `$vocab_override[LANG][TOKEN]`.

Mezi užitečné tokeny definované webem patří:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Tokeny vlastních polí jsou popsány v [Vlastní pole](custom-fields.md). Popisy typu rezervace používají `type.X`, kde `X` je nakonfigurovaný typový kód.

Tyto změny zůstanou při aktualizaci zachovány, protože jsou součástí místní konfigurace. Pokud nová verze změní původní token nebo jeho kontext, ověřte znovu jejich význam.

## Zachování zástupných značek

Jazykové řetězce mohou obsahovat značky funkce `printf`, například `%s`, `%d` nebo poziční zápis `%1$d`. Zachovejte každou značku i její typ. Pořadí argumentů lze v překladu změnit pouze pomocí pozičního zápisu.

Zachovejte také záměrné fragmenty HTML, význam interpunkce a okolní mezery. Pokud je to možné, vyzkoušejte řetězce s nulovým, jednotným i množným počtem.

Pro množné číslo použijte MessageFormatter s větví `other`. Bez `intl` funguje jen `one` pro 1 a `other`.

Zprávy o limitech rezervací, počtu přihlášených a obnovení hesla nyní používají MessageFormatter. Starší vzory `sprintf` v `$vocab_override` stále fungují, ale u pojmenovaných hodnot vyvolají upozornění na zastaralou syntaxi.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Zprávy importu o nových oblastech, místnostech a počtech událostí nyní používají MessageFormatter. Syntaxe apostrofů ICU funguje i bez `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Volba jazyka za běhu

Ve výchozím nastavení MRBS vybírá jazyk z prohlížeče:

```php
$disable_automatic_language_changing = false;
```

Chcete-li vynutit jeden jazyk:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Token se musí shodovat s dostupným souborem `web/lang/lang.*`. Výběr národního prostředí pro data a časy lze přepsat samostatně:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

Hodnotu `$override_locale` musí podporovat také operační systém serveru. `$cli_language` určuje jazyk příkazů spouštěných mimo prohlížeč. Při diagnostice zapisuje `$language_debug = true` informace o jazyce a národním prostředí do chybového protokolu; po odstranění problému tuto volbu opět vypněte.

## Přidání a údržba jazyka aplikace

Referenčním a záložním souborem je anglický soubor. Chcete-li vytvořit jazyk, jehož detekovaný token je `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Poté:

1. Ponechte úvodní řádek PHP a každý klíč `$vocab`.
2. Překládejte hodnoty řetězců, nikoli názvy tokenů.
3. Uložte soubor jako UTF-8.
4. Kromě `&nbsp;` nepoužívejte entity HTML; znaky zapisujte přímo v UTF-8.
5. Zachovejte substituční značky a záměrné označení.
6. Ověřte syntaxi PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Zkontrolujte úplnost

Odstraňte z webového adresáře staré kopie `checklang.php`.

Spusťte `check_language.php` na testovací kopii. Přístup mají jen správci uvedení v `$auth['check_language_users']`.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Vyberte jazyk a spusťte aktualizaci souborů nanečisto. Před uložením změn zkontrolujte duplicitní klíče. Při aktualizaci se originál uloží jako `lang.xx.old`.

## Překlad stránky nápovědy v aplikaci

Text nápovědy nepochází z `$vocab`. Je uložen samostatně:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Vyberte příponu bez podtržítka:

```php
$faqfilelang = 'de';
```

Starší hodnoty, například `'_de'`, jsou kvůli zpětné kompatibilitě stále přijímány, ale již se nedoporučují. Nastavení je nezávislé na jazyce prohlížeče, proto ověřte, že vybraná stránka nápovědy odpovídá cílovému publiku. Místní úpravy dodaných souborů FAQ zdokumentujte a při aktualizaci je znovu použijte nebo slučte.

## Překlad této příručky

Webová stránka s dokumentací používá soubory s příponou:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Angličtina je záložní dokumentace. Tyto soubory neovlivňují uživatelské rozhraní aplikace MRBS ani její stránku nápovědy.

## Postup odolný vůči aktualizacím

1. Texty určené jen pro konkrétní instalaci ukládejte do `$vocab_override`.
2. Udržujte si seznam místně spravovaných jazykových souborů a souborů FAQ.
3. Porovnejte nový `lang.en` s předchozí verzí pro přidané nebo změněné tokeny.
4. Spusťte `php -l` v každém změněném jazykovém souboru.
5. Spusťte `check_language.php` v neveřejné vývojové instanci.
6. Prohlédněte si změny FAQ samostatně.
7. Před nasazením otestujte všechny aktivní jazyky.

## Kontrolní seznam pro ověření

- Detekce prohlížeče a vynucené výchozí nastavení vyberou očekávaný jazyk.
- Chybějící tokeny se zobrazí ve srozumitelné angličtině.
- Navigace, formuláře, chyby, schválení a stránky administrace se vykreslují správně.
- `%s`, `%d` a poziční značky obdrží správné hodnoty.
- Data, časy, dny v týdnu a časová pásma používají zamýšlené národní prostředí.
- Předměty a těla e-mailů, sestavy, exporty a úlohy příkazového řádku používají zamýšlený jazyk.
- Vlastní pole, typy rezervací, zástupné symboly a ověřovací zprávy jsou přeloženy.
- Stránka nápovědy používá očekávaný soubor `site_faq`.
- V protokolech nezůstává trvale zapnuté ladění jazyka ani citlivé hodnoty z formulářů.
