# Texty a překlady

MRBS odděluje slovní zásobu aplikací, formulace specifické pro web, stránky nápovědy a tento manuál MkDocs. Vyberte správnou vrstvu, aby bylo možné upgrady zvládnout.

| Úkol | Správné umístění |
| --- | --- |
| Přejmenujte štítek pro jednu instalaci | `$vocab_override` v `config.inc.php` |
| Přidejte nebo vylepšete jazyk uživatelského rozhraní MRBS | `web/lang/lang.<language>` |
| Přeložte nebo přizpůsobte stránku nápovědy v aplikaci | `web/site_faq/site_faq_<language>.html` |
| Přeložte tento návod | Soubor s jazykovou příponou níže `docs/` |

## Přepsat znění pro jeden web

Neupravujte dodaný jazykový soubor pouze za účelem přejmenování „Místnosti“ nebo změny názvu webu. Najděte token v `web/lang/lang.en` a přepište jej:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Pořadí indexu je vždy jazyk, potom token: `$vocab_override[LANG][TOKEN]`.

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

Přepisy přežijí upgrade, protože žijí v konfiguraci webu. Znovu zkontrolujte jejich význam, pokud vydání změní původní token nebo jeho kontext.

## Zachovejte substituční markery

Jazykové řetězce mohou obsahovat značky `printf`, jako je `%s`, `%d`, nebo poziční tvary, jako je `%1$d`. Zachovejte každou značku a její typ. Překlad může změnit pořadí argumentů pouze s poziční formou.

Zachovejte také záměrné fragmenty HTML, sémantiku interpunkce a okolní mezery. Testovací řetězce s počty nula, jedna a mnoho tam, kde je to možné.

## Vyberte jazyk běhu

Ve výchozím nastavení MRBS vybírá jazyk z prohlížeče:

```php
$disable_automatic_language_changing = false;
```

Vynucení jednoho jazyka:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Token se musí shodovat s dostupným souborem `web/lang/lang.*`. Výběr národního prostředí pro data a časy lze přepsat samostatně:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` musí být podporováno také operačním systémem serveru. `$cli_language` ovládá příkazy spouštěné mimo prohlížeč. Pro diagnostiku zapisuje `$language_debug = true` informace o jazyce a lokalitě do protokolu chyb; po odstranění závady jej znovu deaktivujte.

## Přidejte nebo udržujte jazyk aplikace

Referenčním a záložním souborem je anglický soubor. Chcete-li vytvořit jazyk, jehož detekovaný token je `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

pak:

1. Ponechte úvodní řádek PHP a každý klíč `$vocab`.
2. Překládejte hodnoty řetězců, nikoli názvy tokenů.
3. Uložte soubor jako UTF-8.
4. Nepoužívejte HTML entity kromě `&nbsp;`; psát znaky UTF-8 přímo.
5. Zachovejte substituční značky a záměrné označení.
6. Ověřte syntaxi PHP.

```console
php -l web/lang/lang.xx
```

MRBS nejprve načte anglickou referenci a poté vybraný jazyk, takže chybějící tokeny se vrátí do angličtiny.

### Zkontrolujte úplnost

`checklang.php` porovnává jazykové soubory s `lang.en`. Pro vývojovou instanci ji umístěte nebo uchovejte ve webovém adresáři MRBS a otevřete:

```text
https://example.invalid/mrbs/checklang.php?lang[]=xx
```

Bez výběru jazyka nabízí všechny nainstalované jazykové soubory. Volitelná funkce aktualizace zapisuje soubory, a proto vyžaduje přístup pro zápis; vyhnout se tomu ve výrobě a zkontrolovat generované změny. Po dokončení kontroly omezte nebo odeberte tento vývojový nástroj z veřejného nasazení.

Kontrola syntaxe a `checklang.php` zachycují různé problémy: použijte obojí.

## Přeložte stránku nápovědy v aplikaci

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

Starší hodnoty jako `'_de'` jsou přijímány z důvodu kompatibility, ale jsou zastaralé. Nastavení je nezávislé na jazyce prohlížeče, proto otestujte, zda vybrané časté dotazy odpovídají zamýšlenému publiku. Místní úpravy dodaných souborů FAQ musí být zaznamenány a znovu aplikovány nebo sloučeny během upgradu.

## Přeložte tento návod

Webová stránka s dokumentací používá soubory s příponou:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Angličtina je záložní dokumentace. Tyto soubory neovlivňují uživatelské rozhraní aplikace MRBS ani její stránku nápovědy.

## Pracovní postup bezpečný pro upgrade

1. Do `$vocab_override` vložte formulaci pouze pro stránky.
2. Udržujte si seznam místně spravovaných jazykových souborů a souborů FAQ.
3. Porovnejte nový `lang.en` s předchozí verzí pro přidané nebo změněné tokeny.
4. Spusťte `php -l` v každém změněném jazykovém souboru.
5. Spusťte `checklang.php` na instanci omezeného vývoje.
6. Prohlédněte si změny FAQ samostatně.
7. Před nasazením otestujte všechny aktivní jazyky.

## Kontrolní seznam pro ověření

- Detekce prohlížeče a vynucené výchozí nastavení vyberou očekávaný jazyk.
- Chybějící tokeny se vrátí do srozumitelné angličtiny.
- Navigace, formuláře, chyby, schválení a stránky administrace se vykreslují správně.
- `%s`, `%d` a poziční značky obdrží správné hodnoty.
- Data, časy, dny v týdnu a časová pásma používají zamýšlené národní prostředí.
- Předměty a těla e-mailů, sestavy, exporty a úlohy příkazového řádku používají zamýšlený jazyk.
- Vlastní pole, typy rezervací, zástupné symboly a ověřovací zprávy jsou přeloženy.
- Stránka nápovědy používá očekávaný soubor `site_faq`.
- Protokoly neobsahují žádné trvalé ladění jazyka ani citlivé hodnoty formulářů.