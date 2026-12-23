# Tekst og oversættelser

MRBS adskiller applikationens ordforråd, lokale tekster, hjælpesider og denne MkDocs-manual. Foretag ændringen i det rette lag, så den kan håndteres ved opgraderinger.

| Opgave | Korrekt placering |
| --- | --- |
| Omdøb en etiket for én installation | `$vocab_override` i `config.inc.php` |
| Tilføj eller forbedr et sprog i MRBS-brugerfladen | `web/lang/lang.<language>` |
| Oversæt eller tilpas hjælpesiden i applikationen | `web/site_faq/site_faq_<language>.html` |
| Oversæt denne manual | En fil med sprogsuffiks under `docs/` |

## Skift teksten for én installation

Rediger ikke en medfølgende sprogfil blot for at omdøbe "Lokaler" eller ændre webstedets titel. Find tokenet i `web/lang/lang.en`, og skift det i konfigurationen:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Indeksrækkefølgen er altid sprog, derefter token: `$vocab_override[LANG][TOKEN]`.

Nyttige webstedsdefinerede tokens omfatter:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Tokens til brugerdefinerede felter beskrives i [Brugerdefinerede felter](custom-fields.md). Betegnelser for bookingtyper bruger `type.X`, hvor `X` er den konfigurerede typekode.

Ændringerne bevares ved en opgradering, fordi de ligger i installationens konfiguration. Kontrollér deres betydning igen, hvis en udgivelse ændrer det oprindelige token eller dets kontekst.

## Bevar substitutionsmarkører

Sprogstrenge kan indeholde `printf`-markører såsom `%s`, `%d` eller positionsformer såsom `%1$d`. Bevar hver markør og dens type. En oversættelse kan kun omarrangere argumenter med positionsformen.

Bevar også tilsigtede HTML-fragmenter, betydningen af tegnsætningen og omgivende mellemrum. Test om muligt strenge med antal på nul, én og flere.

Brug MessageFormatter med `other` til flertal. Uden `intl` er kun `one` for 1 og `other` tilgængelige.

Beskeder om bookinggrænser, antal tilmeldte og nulstilling af adgangskoder bruger nu MessageFormatter. Ældre `sprintf`-mønstre i `$vocab_override` virker stadig, men giver en advarsel om forældet syntaks ved navngivne værdier.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Importmeddelelser om nye områder, lokaler og antal begivenheder bruger nu MessageFormatter. ICU-syntaksen for apostroffer virker også uden `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Vælg sprog under drift

Som standard vælger MRBS et sprog fra browseren:

```php
$disable_automatic_language_changing = false;
```

For at tvinge ét sprog:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Tokenet skal svare til en tilgængelig `web/lang/lang.*`-fil. Landestandard for datoer og klokkeslæt kan ændres separat:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` skal også understøttes af serverens operativsystem. `$cli_language` styrer kommandoer, der kører uden for browseren. Ved diagnosticering skriver `$language_debug = true` oplysninger om sprog og landestandard i fejlloggen; deaktivér indstillingen igen efter fejlfinding.

## Tilføj eller vedligehold et applikationssprog

Den engelske fil er reference og reserve. Sådan oprettes et sprog, hvis registrerede token er `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Derefter:

1. Behold PHP åbningslinjen og hver `$vocab` nøgle.
2. Oversæt strengværdier, ikke tokennavne.
3. Gem filen som UTF-8.
4. Brug ikke HTML-entiteter bortset fra `&nbsp;`; skriv UTF-8-tegn direkte.
5. Bevar substitutionsmarkører og bevidst markup.
6. Valider PHP-syntaksen.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Tjek fuldstændigheden

Fjern alle gamle kopier af `checklang.php` fra webmappen.

Kør `check_language.php` på en testkopi. Kun administratorer på listen i `$auth['check_language_users']` har adgang.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Vælg sprog, og lav en prøvekørsel af filopdateringen. Se efter dublerede nøgler, før du gemmer ændringerne. Ved opdateringen gemmes originalen som `lang.xx.old`.

## Oversæt hjælpesiden i applikationen

Hjælpeteksten kommer ikke fra `$vocab`. Den opbevares separat:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Vælg suffikset uden understregning:

```php
$faqfilelang = 'de';
```

Ældre værdier som `'_de'` accepteres af hensyn til bagudkompatibilitet, men frarådes. Indstillingen er uafhængig af browserens sprog, så kontrollér, at den valgte hjælpeside passer til målgruppen. Dokumentér lokale ændringer af de medfølgende FAQ-filer, og genanvend eller flet dem ved en opgradering.

## Oversæt denne manual

Dokumentationswebstedet bruger suffiksfiler:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Engelsk er dokumentationens reservesprog. Filerne påvirker hverken MRBS-applikationens brugerflade eller dens hjælpeside.

## Arbejdsgang, der tåler opgraderinger

1. Læg kun tekst til den konkrete installation i `$vocab_override`.
2. Hold en liste over lokalt vedligeholdte sprog- og FAQ-filer.
3. Sammenlign en ny `lang.en` med den tidligere version for tilføjede eller ændrede tokens.
4. Kør `php -l` på hver ændret sprogfil.
5. Kør `check_language.php` på en ikke-offentlig udviklingsinstallation.
6. Gennemgå ofte stillede spørgsmål separat.
7. Test alle aktive sprog før implementering.

## Verifikationstjekliste

- Browserregistrering og et tvunget standardsprog vælger det forventede sprog.
- Manglende tokens falder tilbage til forståeligt engelsk.
- Navigation, formularer, fejl, godkendelser og administrationssider gengives korrekt.
- `%s`, `%d` og positionsmarkører modtager de rigtige værdier.
- Datoer, klokkeslæt, ugedage og tidszoner bruger den tilsigtede lokalitet.
- E-mailemner og tekster, rapporter, eksporter og kommandolinjejob bruger det tilsigtede sprog.
- Brugerdefinerede felter, reservationstyper, pladsholdere og valideringsmeddelelser oversættes.
- Hjælpesiden bruger den forventede `site_faq`-fil.
- Logfiler indeholder ingen vedvarende sprogfejlretning eller følsomme formularværdier.
