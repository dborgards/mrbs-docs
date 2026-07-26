# Tekst og oversættelser

MRBS adskiller applikationsordforråd, webstedsspecifik formulering, hjælpesider og denne MkDocs-manual. Vælg det korrekte lag, så opgraderinger forbliver håndterbare.

| Opgave | Korrekt placering |
| --- | --- |
| Omdøb en etiket for én installation | `$vocab_override` i `config.inc.php` |
| Tilføj eller forbedre et MRBS UI-sprog | `web/lang/lang.<language>` |
| Oversæt eller tilpas hjælpesiden i applikationen | `web/site_faq/site_faq_<language>.html` |
| Oversæt denne manual | En fil med sprogsuffiks under `docs/` |

## Tilsidesæt ordlyden for ét websted

Rediger ikke en afsendt sprogfil blot for at omdøbe "Værelse" eller ændre webstedets titel. Find tokenet i `web/lang/lang.en`, og tilsidesæt det derefter:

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

Custom-field tokens er beskrevet i [Brugerdefinerede felter](custom-fields.md). Beskrivelser af bookingtype bruger `type.X`, hvor `X` er den konfigurerede typekode.

Tilsidesættelser overlever en opgradering, fordi de lever i webstedskonfigurationen. Tjek deres betydning igen, hvis en udgivelse ændrer det originale token eller dets kontekst.

## Bevar substitutionsmarkører

Sprogstrenge kan indeholde `printf`-markører såsom `%s`, `%d` eller positionsformer såsom `%1$d`. Bevar hver markør og dens type. En oversættelse kan kun omarrangere argumenter med positionsformen.

Bevar også bevidste HTML-fragmenter, tegnsætningssemantik og omgivende mellemrum. Teststrenge med tællinger på nul, én og mange, hvor det er relevant.

## Vælg runtime-sprog

Som standard vælger MRBS et sprog fra browseren:

```php
$disable_automatic_language_changing = false;
```

For at tvinge ét sprog:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Tokenet skal matche en tilgængelig `web/lang/lang.*`-fil. Landevalg for datoer og tidspunkter kan tilsidesættes separat:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` skal også understøttes af serveroperativsystemet. `$cli_language` styrer kommandoer, der kører uden for browseren. Til diagnose skriver `$language_debug = true` sprog- og lokalitetsoplysninger til fejlloggen; deaktiver det igen efter fejlfinding.

## Tilføj eller vedligehold et applikationssprog

Den engelske fil er reference og reserve. Sådan oprettes et sprog, hvis registrerede token er `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Derefter:

1. Behold PHP åbningslinjen og hver `$vocab` nøgle.
2. Oversæt strengværdier, ikke tokennavne.
3. Gem filen som UTF-8.
4. Brug ikke HTML-enheder undtagen `&nbsp;`; skrive UTF-8 tegn direkte.
5. Bevar substitutionsmarkører og bevidst markup.
6. Valider PHP-syntaksen.

```console
php -l web/lang/lang.xx
```

MRBS indlæser først den engelske reference og derefter det valgte sprog, så manglende tokens falder tilbage til engelsk.

### Tjek fuldstændigheden

`checklang.php` sammenligner sprogfiler med `lang.en`. For en udviklingsforekomst skal du placere eller beholde den i webbiblioteket MRBS og åbne:

```text
https://example.invalid/mrbs/checklang.php?lang[]=xx
```

Uden sprogvalg tilbyder den alle installerede sprogfiler. Den valgfrie opdateringsfunktion skriver filer og kræver derfor skriveadgang; undgå det på produktion og gennemgå genererede ændringer. Begræns eller fjern dette udviklingsværktøj fra en offentlig implementering, når kontrollen er fuldført.

Syntakskontrol og `checklang.php` fanger forskellige problemer: brug begge.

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

Ældre værdier såsom `'_de'` accepteres for kompatibilitet, men udfases. Indstillingen er uafhængig af browsersproget, så test at den valgte FAQ matcher den tilsigtede målgruppe. Lokale redigeringer af afsendte FAQ-filer skal registreres og genanvendes eller flettes under en opgradering.

## Oversæt denne manual

Dokumentationswebstedet bruger suffiksfiler:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Engelsk er dokumentationens tilbagefald. Disse filer påvirker ikke MRBS-applikationens brugergrænseflade eller dens hjælpeside.

## Opgraderingssikker arbejdsgang

1. Indsæt kun webstedstekst i `$vocab_override`.
2. Hold en liste over lokalt vedligeholdte sprog- og FAQ-filer.
3. Sammenlign en ny `lang.en` med den tidligere version for tilføjede eller ændrede tokens.
4. Kør `php -l` på hver ændret sprogfil.
5. Kør `checklang.php` på en begrænset udviklingsforekomst.
6. Gennemgå ofte stillede spørgsmål separat.
7. Test alle aktive sprog før implementering.

## Verifikationstjekliste

- Browsergenkendelse og tvungen standard vælger det forventede sprog.
- Manglende tokens falder tilbage til forståeligt engelsk.
- Navigation, formularer, fejl, godkendelser og administrationssider gengives korrekt.
- `%s`, `%d` og positionsmarkører modtager de rigtige værdier.
- Datoer, klokkeslæt, ugedage og tidszoner bruger den tilsigtede lokalitet.
- E-mailemner og tekster, rapporter, eksporter og kommandolinjejob bruger det tilsigtede sprog.
- Brugerdefinerede felter, reservationstyper, pladsholdere og valideringsmeddelelser oversættes.
- Hjælp-siden bruger den forventede `site_faq`-fil.
- Logfiler indeholder ingen vedvarende sprogfejlretning eller følsomme formularværdier.