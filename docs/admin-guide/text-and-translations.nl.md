# Tekst en vertalingen

MRBS scheidt de toepassingsvocabulaire, sitespecifieke bewoordingen, Help-pagina's en deze MkDocs-handleiding. Kies de juiste laag zodat upgrades beheersbaar blijven.

| Taak | Correcte locatie |
| --- | --- |
| Hernoem een ​​label voor één installatie | `$vocab_override` in `config.inc.php` |
| Voeg een MRBS UI-taal toe of verbeter deze | `web/lang/lang.<language>` |
| Vertaal of pas de Help-pagina van de toepassing aan | `web/site_faq/site_faq_<language>.html` |
| Vertaal deze handleiding | Een bestand met een taalachtervoegsel hieronder `docs/` |

## Formulering voor één site negeren

Bewerk een verzonden taalbestand niet alleen maar om de naam “Ruimte” te wijzigen of de titel van de site te wijzigen. Zoek het token in `web/lang/lang.en` en overschrijf het:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

De indexvolgorde is altijd taal en vervolgens token: `$vocab_override[LANG][TOKEN]`.

Nuttige, door de site gedefinieerde tokens zijn onder meer:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Tokens met aangepaste velden worden beschreven in [Aangepaste velden](custom-fields.md). Beschrijvingen van het boekingstype gebruiken `type.X`, waarbij `X` de geconfigureerde typecode is.

Overschrijvingen overleven een upgrade omdat ze in de siteconfiguratie voorkomen. Controleer hun betekenis opnieuw als een release het originele token of de context ervan verandert.

## Behoud vervangingsmarkeringen

Taalreeksen kunnen `printf`-markeringen bevatten, zoals `%s`, `%d`, of positionele vormen zoals `%1$d`. Bewaar elke markering en het type ervan. Een vertaling kan argumenten alleen herschikken met de positionele vorm.

Bewaar ook opzettelijke HTML-fragmenten, interpunctie-semantiek en omringende spaties. Test tekenreeksen met tellingen van nul, één en veel, waar van toepassing.

Gebruik MessageFormatter met `other` voor meervouden. Zonder `intl` zijn alleen `one` voor 1 en `other` beschikbaar.

Boekingslimieten, aantallen deelnemers en wachtwoordherstel gebruiken nu MessageFormatter. Oude `sprintf`-patronen in `$vocab_override` werken nog, maar geven bij benoemde waarden een waarschuwing over verouderde syntaxis.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Importmeldingen over nieuwe gebieden, ruimtes en aantallen afspraken gebruiken nu MessageFormatter. De ICU-syntaxis voor apostrofs werkt ook zonder `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Selecteer de taal van de gebruikersinterface

Standaard kiest MRBS een taal uit de browser:

```php
$disable_automatic_language_changing = false;
```

Eén taal forceren:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Het token moet overeenkomen met een beschikbaar bestand `web/lang/lang.*`. De lokale selectie voor datums en tijden kan afzonderlijk worden overschreven:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` moet ook worden ondersteund door het serverbesturingssysteem. `$cli_language` besturingsopdrachten worden buiten de browser uitgevoerd. Voor diagnose schrijft `$language_debug = true` taal- en landinstellingsinformatie naar het foutenlogboek; schakel het opnieuw uit na het oplossen van problemen.

## Een toepassingstaal toevoegen of onderhouden

Het Engelstalige bestand is de referentie en fallback. Om een taal te maken waarvan het gedetecteerde token `xx` is:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Dan:

1. Bewaar de openingszin PHP en elke sleutel `$vocab`.
2. Vertaal tekenreekswaarden, niet tokennamen.
3. Sla het bestand op als UTF-8.
4. Gebruik geen HTML-entiteiten behalve `&nbsp;`; schrijf UTF-8-tekens rechtstreeks.
5. Behoud vervangingsmarkeringen en opzettelijke markeringen.
6. Valideer de syntaxis PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Controleer de volledigheid

Verwijder oude kopieën van `checklang.php` uit de webmap.

Voer `check_language.php` uit op een testkopie. Alleen beheerders die in `$auth['check_language_users']` staan, hebben toegang.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Kies de taal en simuleer de bestandsupdate. Controleer op dubbele sleutels voordat u de wijzigingen opslaat. Bij de update wordt het origineel bewaard als `lang.xx.old`.

## Vertaal de Help-pagina van de toepassing

De Help-tekst komt niet van `$vocab`. Het wordt apart opgeslagen:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Selecteer het achtervoegsel zonder onderstrepingsteken:

```php
$faqfilelang = 'de';
```

Oudere waarden zoals `'_de'` worden geaccepteerd voor compatibiliteit, maar zijn verouderd. De instelling is onafhankelijk van de browsertaal, dus test of de geselecteerde FAQ overeenkomt met de beoogde doelgroep. Lokale bewerkingen van verzonden FAQ-bestanden moeten tijdens een upgrade worden vastgelegd en opnieuw worden toegepast of samengevoegd.

## Vertaal deze handleiding

De documentatiewebsite gebruikt achtervoegselbestanden:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Engels is de fallback voor documentatie. Deze bestanden hebben geen invloed op de gebruikersinterface van de toepassing MRBS of de Help-pagina ervan.

## Upgradeveilige workflow

1. Plaats de tekst voor alleen de site in `$vocab_override`.
2. Houd een lijst bij van lokaal onderhouden taal- en FAQ-bestanden.
3. Vergelijk een nieuwe `lang.en` met de vorige versie voor toegevoegde of gewijzigde tokens.
4. Voer `php -l` uit op elk gewijzigd taalbestand.
5. Voer `check_language.php` uit op een beperkt ontwikkelingsexemplaar.
6. Bekijk de wijzigingen in de veelgestelde vragen afzonderlijk.
7. Test alle actieve talen vóór implementatie.

## Controlelijst voor verificatie

- Browserdetectie en de geforceerde standaard selecteren de verwachte taal.
- Ontbrekende tokens vallen terug op begrijpelijk Engels.
- Navigatie-, formulieren-, fouten-, goedkeurings- en beheerpagina's worden correct weergegeven.
- `%s`, `%d` en positiemarkeringen krijgen de juiste waarden.
- Datums, tijden, weekdagen en tijdzones gebruiken de beoogde landinstelling.
- E-mailonderwerpen en -teksten, rapporten, exports en opdrachtregeltaken gebruiken de bedoelde taal.
- Aangepaste velden, boekingstypen, tijdelijke aanduidingen en validatieberichten worden vertaald.
- De Help-pagina gebruikt het verwachte bestand `site_faq`.
- Logboeken bevatten geen permanente taalfoutopsporing of gevoelige formulierwaarden.
