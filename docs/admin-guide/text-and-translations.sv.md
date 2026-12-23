# Text och översättningar

MRBS skiljer mellan programmets ordlista, platsspecifika texter, hjälpsidor och den här MkDocs-handboken. Välj rätt nivå för ändringen så att uppgraderingar förblir hanterbara.

| Uppgift | Rätt plats |
| --- | --- |
| Byt namn på en etikett för en installation | `$vocab_override` i `config.inc.php` |
| Lägg till eller förbättra ett MRBS UI-språk | `web/lang/lang.<language>` |
| Översätt eller anpassa hjälpsidan i applikationen | `web/site_faq/site_faq_<language>.html` |
| Översätt den här manualen | En fil med språksuffix nedan `docs/` |

## Åsidosätt ordalydelsen för en webbplats

Redigera inte en skickad språkfil bara för att byta namn på "Rum" eller ändra webbplatsens titel. Hitta token i `web/lang/lang.en` och åsidosätt den sedan:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Indexordningen är alltid språk, sedan token: `$vocab_override[LANG][TOKEN]`.

Användbara platsdefinierade tokens inkluderar:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Custom-field tokens beskrivs i [Anpassade fält](custom-fields.md). Beskrivningar av bokningstyp använder `type.X`, där `X` är den konfigurerade typkoden.

Åsidosättningar överlever en uppgradering eftersom de lever i webbplatsens konfiguration. Kontrollera deras innebörd igen om en utgåva ändrar den ursprungliga token eller dess sammanhang.

## Bevara ersättningsmarkörer

Språksträngar kan innehålla `printf`-markörer som `%s`, `%d` eller positionsformer som `%1$d`. Bevara varje markör och dess typ. En översättning kan endast ordna om argument med positionsformen.

Bevara även avsiktliga HTML-fragment, skiljeteckensemantik och omgivande utrymmen. Teststrängar med noll, ett och många där tillämpligt.

Använd MessageFormatter med `other` för plural. Utan `intl` finns bara `one` för 1 och `other`.

Meddelanden om bokningsgränser, antal anmälda och lösenordsåterställning använder nu MessageFormatter. Äldre `sprintf`-mönster i `$vocab_override` fungerar fortfarande men ger en varning om föråldrad syntax vid namngivna värden.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Importmeddelanden om nya områden, rum och antal händelser använder nu MessageFormatter. ICU:s syntax för apostrofer fungerar även utan `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Välj körtidsspråk

Som standard väljer MRBS ett språk från webbläsaren:

```php
$disable_automatic_language_changing = false;
```

För att tvinga fram ett språk:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Token måste matcha en tillgänglig `web/lang/lang.*`-fil. Val av språk för datum och tider kan åsidosättas separat:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` måste också stödjas av serverns operativsystem. `$cli_language` kontrollerar kommandon som körs utanför webbläsaren. För diagnos skriver `$language_debug = true` språk- och lokalinformation till felloggen; inaktivera den igen efter felsökning.

## Lägg till eller underhåll ett applikationsspråk

Den engelska filen är referens och reserv. Så här skapar du ett språk vars identifierade token är `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Sedan:

1. Behåll öppningslinjen PHP och varje `$vocab`-nyckel.
2. Översätt strängvärden, inte tokennamn.
3. Spara filen som UTF-8.
4. Använd inte HTML-entiteter förutom `&nbsp;`; skriv UTF-8-tecken direkt.
5. Bevara ersättningsmarkörer och avsiktlig markering.
6. Validera syntaxen PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Kontrollera fullständigheten

Ta bort gamla kopior av `checklang.php` från webbkatalogen.

Kör `check_language.php` på en testkopia. Endast administratörer som finns med i `$auth['check_language_users']` har åtkomst.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Välj språk och provkör filuppdateringen. Kontrollera om det finns dubbla nycklar innan du sparar ändringarna. Vid uppdateringen sparas originalet som `lang.xx.old`.

## Översätt hjälpsidan i applikationen

Hjälptexten kommer inte från `$vocab`. Den lagras separat:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Välj suffixet utan understreck:

```php
$faqfilelang = 'de';
```

Äldre värden som `'_de'` accepteras för kompatibilitet men fasas ut. Inställningen är oberoende av webbläsarens språk, så testa att vald FAQ matchar den avsedda målgruppen. Lokala redigeringar av skickade FAQ-filer måste registreras och tillämpas igen eller slås samman under en uppgradering.

## Översätt den här manualen

Dokumentationswebbplatsen använder suffixfiler:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Engelska är dokumentationens reserv. Dessa filer påverkar inte applikationens MRBS eller dess hjälpsida.

## Uppgraderingssäkert arbetsflöde

1. Sätt endast webbplatsens ordalydelse i `$vocab_override`.
2. Håll en lista över lokalt underhållna språk- och FAQ-filer.
3. Jämför en ny `lang.en` med den tidigare versionen för tillagda eller ändrade tokens.
4. Kör `php -l` på varje ändrad språkfil.
5. Kör `check_language.php` på en begränsad utvecklingsinstans.
6. Granska ändringar av vanliga frågor separat.
7. Testa alla aktiva språk före implementering.

## Verifieringschecklista

- Webbläsardetektering och påtvingad standard väljer det förväntade språket.
- Saknade tokens faller tillbaka till begriplig engelska.
- Navigering, formulär, fel, godkännanden och administrationssidor återges korrekt.
- `%s`, `%d` och positionsmarkörer får rätt värden.
- Datum, tider, veckodagar och tidszoner använder det avsedda språket.
- E-postämnen och texter, rapporter, exporter och kommandoradsjobb använder det avsedda språket.
- Anpassade fält, bokningstyper, platshållare och valideringsmeddelanden översätts.
- Hjälpsidan använder den förväntade `site_faq`-filen.
- Loggar innehåller inga ihållande språkfelsökning eller känsliga formulärvärden.
