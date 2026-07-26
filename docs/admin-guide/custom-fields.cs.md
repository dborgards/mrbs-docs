# Vlastní pole

MRBS 1.12.2 může objevit další sloupce databáze a použít je jako pole pro rezervace, pokoje a uživatele. Vlastní pole jsou tedy rozšíření schématu, nikoli nastavení, která automaticky vytvářejí sloupce.

!!! warning "Nejdříve zálohujte"

    Zálohujte databázi a otestujte změnu na neprodukční instanci. Upgrady MRBS nevytvářejí, nemigrují ani neodstraňují sloupce specifické pro daný web.

## Kde jsou podporována vlastní pole

| Databázová tabulka | Účel | Důležité pravidlo |
| --- | --- | --- |
| `entry` | Další údaje pro individuální rezervaci | Přidejte stejný sloupec k `repeat` |
| `repeat` | Údaje šablony pro opakovanou rezervaci | Udržujte název, typ, délku, možnost null a výchozí identické s `entry` |
| `room` | Další vlastnosti místnosti nebo zdroje | Zobrazuje se a upravuje s daty místnosti |
| `users` | Extra data uživatelského profilu | Používá se pouze s ověřením databáze |

Sloupec `entry` bez identického sloupce `repeat` způsobí selhání opakujících se operací rezervace. Považujte pár za jednu změnu schématu.

V názvu sloupce používejte pouze písmena, čísla a podtržítka. Pro kompatibilitu s PostgreSQL jej začněte písmenem nebo podtržítkem. Preferujte stabilní jména s malými písmeny, jako je `participant_count` nebo `catering`.

## Podporované typy databází

| Typ SQL | MRBS ovládání |
| --- | --- |
| `TEXT` | Víceřádkový text |
| `VARCHAR` | Zadávání textu nebo víceřádkový text v závislosti na jeho maximální délce |
| `DATE` | Zadání data |
| `DECIMAL` / `NUMERIC` | Zadání čísla |
| `INT` | Vstup celého čísla |
| `SMALLINT` / `TINYINT` | Zaškrtávací políčko, interpretováno jako logická hodnota |

Použijte `SMALLINT` pro booleovská vlastní pole na PostgreSQL a `TINYINT` na MySQL. Jiné typy sloupců nejsou podporovány automatickým zpracováním vlastních polí.

## Přidejte pole do schématu

Příklady předpokládají výchozí předponu tabulky `mrbs_`. Nahraďte jej, pokud má `$db_tbl_prefix` jinou hodnotu.

### Rezervační pole

Tento příklad přidává volitelnou volbu stravování:

```sql
ALTER TABLE mrbs_entry
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;

ALTER TABLE mrbs_repeat
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;
```

Oba příkazy pracují s MySQL a PostgreSQL. Před otevřením rezervačního formuláře ověřte výsledné definice v obou tabulkách.

### Zaškrtávací políčko místnosti

=== "MySQL"

    ```sql
    ALTER TABLE mrbs_room
      ADD COLUMN coffee_machine TINYINT NOT NULL DEFAULT 0;
    ```

=== "PostgreSQL"

    ```sql
    ALTER TABLE mrbs_room
      ADD COLUMN coffee_machine SMALLINT NOT NULL DEFAULT 0;
    ```

V MRBS 1.12.2 se při vytvoření nového řádku použije výchozí nastavení databáze. Výchozí hodnoty volte záměrně, zejména pro povinná pole a zaškrtávací políčka.

## Dejte poli přeložený štítek

Bez přepsání MRBS odvozuje popisek z názvu sloupce. Definujte jeden štítek na aktivní jazyk v `config.inc.php`:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';
```

Pro pár `entry`/`repeat` definujte pouze `entry.catering`; není potřeba žádný token `repeat.catering`. Místnost a uživatelská pole používají tokeny jako `room.coffee_machine` a `users.phone`.

Viz [Texty a překlady](text-and-translations.md) pro přepsání slovní zásoby, jazykové soubory a přeložené stránky nápovědy.

## Vyberte chování vstupu

### Pevné volby

`$select_options` nahradí volný vstup výběrovým seznamem:

```php
$select_options['entry.catering'] = array(
    ''  => 'Please select',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);
```

Pro asociativní pole MRBS ukládá klíč (`c`) a zobrazuje, vyhledává a hlásí hodnotu (`Coffee`). To umožňuje změnu znění bez přepisování uložených dat.

Vyhněte se klíčům, které se skládají pouze z číslic: PHP převádí klíče řetězce podobné celému číslu na celá čísla, takže MRBS může pole interpretovat jako indexované. Zahrňte prázdnou volbu, když povinný výběr musí začít nevybraný.

`$select_options` je podporováno pro `entry.name`, `entry.description`, vlastní pole `entry` a vlastní pole `users`. Konfigurované titulky možností jsou řetězce pro celý web; samotný štítek pole lze přeložit pomocí `$vocab_override`.

### Návrhy s volným vstupem

Použijte `$datalist_options` pro návrhy a zároveň přijměte jinou hodnotu:

```php
$datalist_options['entry.catering'] = array(
    'Coffee',
    'Sandwiches',
    'Hot lunch',
);
```

Podporuje stejná pole jako `$select_options`. U asociativních seznamů dat může být uložený klíč pro uživatele překvapivý, takže před použitím otestujte chování.

## Povinná, soukromá a ověřená pole

Všude nastavte povinné pole:

```php
$is_mandatory_field['entry.catering'] = true;
```

Nebo pouze v oblastech s ID databáze 1 a 3:

```php
$is_mandatory_field['entry.catering'] = array(1, 3);
```

Povinná pravidla specifická pro oblast se vztahují pouze na pole `entry`. Před odesláním musí být zaškrtnuto povinné zaškrtávací políčko.

Soukromá vlastní pole jsou podporována pro `entry` a `users`:

```php
$is_private_field['entry.internal_notes'] = true;
$is_private_field['users.phone'] = true;
```

To chrání hodnotu pouze v případě, že jsou povoleny a nakonfigurovány soukromé rezervace. Otestujte každou relevantní roli; nepoužívejte soukromí uživatelského rozhraní jako náhradu za minimalizaci citlivých dat.

Ověření vzoru je v současnosti omezeno na vlastní textová pole `users`:

```php
$pattern['users.zip_code'] = '^[0-9]{5}(?:-[0-9]{4})?$';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a ZIP code such as 12345 or 12345-6789';
```

Vstupní textová pole mohou mít přeložené zástupné symboly:

```php
$vocab_override['en']['entry.catering.placeholder'] =
    'State allergies or special requirements';
```

Vzory na straně klienta zlepšují zpětnou vazbu, ale nemění pole v bezpečné místo pro tajemství nebo nedůvěryhodné označení.

## Kontrolní pořadí polí

Umístěte rezervační pole explicitně na stránky vytváření a prohlížení:

```php
$edit_entry_field_order = array(
    'name',
    'catering',
    'description',
);
```

Pole, která nejsou uvedena, jsou připojena v normálním pořadí. Vlastní pole lze také umístit do formuláře pro vyhledávání sestavy:

```php
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
    'roommatch',
);
```

## Kompletní příklad

Po přidání `catering` do obou rezervačních tabulek:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';

$select_options['entry.catering'] = array(
    ''  => '—',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);

$is_mandatory_field['entry.catering'] = array(1, 3);
$edit_entry_field_order = array('name', 'catering', 'description');
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
);
```

Popisky možností v tomto příkladu zůstávají stejné ve všech jazycích uživatelského rozhraní. Pokud jsou požadavkem přeložené titulky možností, navrhněte a otestujte rozšíření specifické pro daný web místo toho, abyste předpokládali, že je `$select_options` přeloží automaticky.

## Změňte, odstraňte a upgradujte

Před zkrácením sloupce nebo změnou jeho typu zkontrolujte existující hodnoty a otestujte převod. Před odebráním pole odstraňte jeho konfigurační odkazy, nasaďte tuto změnu, ověřte, zda aplikace funguje, a teprve poté sloupec zrušte běžným procesem změny databáze. U rezervačních polí změňte `entry` i `repeat`.

Zaznamenejte každý vlastní sloupec do provozní dokumentace webu a znovu jej zkontrolujte po každém upgradu MRBS. Standardní skripty schémat MRBS tyto sloupce nevlastní.

## Kontrolní seznam pro ověření

- Definice `entry` a `repeat` jsou identické pro každé rezervační pole.
- Vytváření, úpravy, prohlížení, kopírování a mazání rezervace funguje.
- Opakující se řadu a jeden výskyt lze správně upravit.
- Na nové záznamy se použijí výchozí hodnoty databáze.
- Povinné, soukromé, výběrové, datové a ověřovací chování funguje podle role a oblasti.
- Štítky se zobrazují ve všech nakonfigurovaných jazycích.
- Vyhledávání, sestavy, e-mail, export kalendáře a import/export zobrazují bezpečné hodnoty.
- Správa místností a uživatelů zobrazuje pouze zamýšlená pole.
- Postupy zálohování a obnovy zahrnují rozšířené schéma.