# Tekst og oversettelser

MRBS skiller programvokabular, stedsspesifikke ordlyd, hjelpesider og denne MkDocs-manualen. Velg riktig lag slik at oppgraderinger forblir håndterbare.

| Oppgave | Riktig plassering |
| --- | --- |
| Gi nytt navn til en etikett for én installasjon | `$vocab_override` i `config.inc.php` |
| Legg til eller forbedre et MRBS UI-språk | `web/lang/lang.<language>` |
| Oversett eller tilpass hjelpesiden i applikasjonen | `web/site_faq/site_faq_<language>.html` |
| Oversett denne håndboken | En fil med språksuffiks under `docs/` |

## Overstyr ordlyden for ett nettsted

Ikke rediger en sendt språkfil bare for å gi nytt navn til "Rom" eller endre nettstedets tittel. Finn tokenet i `web/lang/lang.en`, og overstyr det:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Indeksrekkefølgen er alltid språk, deretter token: `$vocab_override[LANG][TOKEN]`.

Nyttige stedsdefinerte tokens inkluderer:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Egendefinerte felt-tokens er beskrevet i [Egendefinerte felt](custom-fields.md). Bestillingstypebeskrivelser bruker `type.X`, der `X` er den konfigurerte typekoden.

Overstyringer overlever en oppgradering fordi de lever i nettstedskonfigurasjonen. Kontroller betydningen på nytt hvis en utgivelse endrer det originale tokenet eller dets kontekst.

## Ta vare på erstatningsmarkører

Språkstrenger kan inneholde `printf`-markører som `%s`, `%d` eller posisjonsformer som `%1$d`. Bevar hver markør og dens type. En oversettelse kan omorganisere argumenter bare med posisjonsformen.

Ta også vare på bevisste HTML-fragmenter, tegnsettingssemantikk og omkringliggende mellomrom. Teststrenger med antall null, én og mange der det er aktuelt.

Bruk MessageFormatter med `other` for flertall. Uten `intl` er bare `one` for 1 og `other` tilgjengelige.

Meldinger om bestillingsgrenser, antall påmeldte og tilbakestilling av passord bruker nå MessageFormatter. Eldre `sprintf`-mønstre i `$vocab_override` virker fortsatt, men gir en advarsel om foreldet syntaks ved navngitte verdier.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Importmeldinger om nye områder, rom og antall hendelser bruker nå MessageFormatter. ICU-syntaksen for apostrofer fungerer også uten `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Velg språk for brukergrensesnittet

Som standard velger MRBS et språk fra nettleseren:

```php
$disable_automatic_language_changing = false;
```

For å tvinge ett språk:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Tokenet må samsvare med en tilgjengelig `web/lang/lang.*`-fil. Valg av språk for datoer og klokkeslett kan overstyres separat:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` må også støttes av serveroperativsystemet. `$cli_language` kontrollerer kommandoer som kjøres utenfor nettleseren. For diagnose skriver `$language_debug = true` språk- og lokalitetsinformasjon til feilloggen; deaktiver den igjen etter feilsøking.

## Legg til eller vedlikehold et applikasjonsspråk

Den engelske filen er referansen og fallback. Slik oppretter du et språk hvis oppdagede token er `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Deretter:

1. Behold PHP-åpningslinjen og hver `$vocab`-nøkkel.
2. Oversett strengverdier, ikke tokennavn.
3. Lagre filen som UTF-8.
4. Ikke bruk HTML-enheter bortsett fra `&nbsp;`; skrive UTF-8-tegn direkte.
5. Bevar erstatningsmarkører og tilsiktet markering.
6. Valider PHP-syntaksen.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Sjekk fullstendighet

Fjern gamle kopier av `checklang.php` fra webkatalogen.

Kjør `check_language.php` på en testkopi. Bare administratorer som står i `$auth['check_language_users']`, har tilgang.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Velg språk og prøvekjør filoppdateringen. Se etter dupliserte nøkler før du lagrer endringene. Ved oppdatering lagres originalen som `lang.xx.old`.

## Oversett hjelpesiden i applikasjonen

Hjelpeteksten kommer ikke fra `$vocab`. Den lagres separat:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Velg suffikset uten understrek:

```php
$faqfilelang = 'de';
```

Eldre verdier som `'_de'` er akseptert for kompatibilitet, men avviklet. Innstillingen er uavhengig av nettleserspråket, så test at den valgte FAQ-en samsvarer med den tiltenkte målgruppen. Lokale endringer av sendte FAQ-filer må registreres og brukes på nytt eller slås sammen under en oppgradering.

## Oversett denne håndboken

Dokumentasjonsnettstedet bruker suffiksfiler:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Engelsk er dokumentasjonsreserven. Disse filene påvirker ikke MRBS-applikasjonens brukergrensesnitt eller hjelpesiden.

## Oppgraderingssikker arbeidsflyt

1. Plasser kun nettstedstekst i `$vocab_override`.
2. Hold en liste over lokalt vedlikeholdte språk- og FAQ-filer.
3. Sammenlign en ny `lang.en` med den forrige versjonen for lagt til eller endret tokens.
4. Kjør `php -l` på hver endrede språkfil.
5. Kjør `check_language.php` på en begrenset utviklingsforekomst.
6. Se endringer i vanlige spørsmål separat.
7. Test alle aktive språk før distribusjon.

## Sjekkliste for verifisering

- Nettleserdeteksjon og tvungen standard velger det forventede språket.
- Manglende tokens faller tilbake til forståelig engelsk.
- Navigering, skjemaer, feil, godkjenninger og administrasjonssider gjengis riktig.
- `%s`, `%d` og posisjonsmarkører mottar de riktige verdiene.
- Datoer, klokkeslett, ukedager og tidssoner bruker den tiltenkte lokaliteten.
- E-postemner og tekster, rapporter, eksporter og kommandolinjejobber bruker det tiltenkte språket.
- Egendefinerte felt, bestillingstyper, plassholdere og valideringsmeldinger oversettes.
- Hjelpesiden bruker den forventede `site_faq`-filen.
- Logger inneholder ingen vedvarende språkfeilsøking eller sensitive skjemaverdier.
