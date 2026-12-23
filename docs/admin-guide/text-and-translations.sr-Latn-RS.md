# Tekst i prevodi

MRBS odvaja rečnik aplikacije, tekstove konkretnog sajta, stranice pomoći i ovaj MkDocs priručnik. Izaberite odgovarajući nivo izmena kako bi nadogradnje ostale jednostavne.

| Zadatak | Tačna lokacija |
| --- | --- |
| Preimenujte oznaku za jednu instalaciju | `$vocab_override` u `config.inc.php` |
| Dodajte ili poboljšajte MRBS UI jezik | `web/lang/lang.<language>` |
| Prevedite ili prilagodite stranicu pomoći u aplikaciji | `web/site_faq/site_faq_<language>.html` |
| Prevedite ovaj priručnik | Datoteka sa jezičkim sufiksom ispod `docs/` |

## Zameni formulaciju za jedan sajt

Nemojte uređivati isporučenu jezičku datoteku samo da biste preimenovali „Soba“ ili promenili naslov sajta. Pronađite token u `web/lang/lang.en`, a zatim ga zamenite:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Redosled indeksa je uvek jezik, a zatim token: `$vocab_override[LANG][TOKEN]`.

Korisni tokeni definisani na sajtu uključuju:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Tokeni prilagođenog polja su opisani u [Prilagođena polja](custom-fields.md). Opisi tipa rezervacije koriste `type.X`, gde je `X` konfigurisani kod tipa.

Zaobilaženja preživljavaju nadogradnju jer žive u konfiguraciji sajta. Ponovo proverite njihovo značenje ako izdanje promeni originalni token ili njegov kontekst.

## Sačuvajte markere zamene

Nizovi jezika mogu da sadrže markere `printf` kao što su `%s`, `%d` ili pozicione forme kao što je `%1$d`. Sačuvajte svaki marker i njegovu vrstu. Prevod može preurediti argumente samo sa pozicionom formom.

Takođe sačuvajte namerno HTML fragmente, semantiku interpunkcije i okolne prostore. Test stringovi sa brojem nula, jedan i mnogo gde je primenljivo.

Za množinu koristite MessageFormatter sa opcijom `other`. Bez `intl` dostupni su samo `one` za 1 i `other`.

Poruke o ograničenjima rezervacija, broju prijavljenih i ponovnom postavljanju lozinke sada koriste MessageFormatter. Stari obrasci `sprintf` u `$vocab_override` i dalje rade, ali za imenovane vrednosti prikazuju upozorenje o zastareloj sintaksi.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Poruke pri uvozu o novim oblastima, sobama i broju događaja sada koriste MessageFormatter. ICU sintaksa za apostrofe radi i bez `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Izaberite jezik za izvršavanje

Podrazumevano, MRBS bira jezik iz pretraživača:

```php
$disable_automatic_language_changing = false;
```

Da biste prisilili jedan jezik:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Token mora da odgovara dostupnoj `web/lang/lang.*` datoteci. Izbor lokalnog jezika za datume i vremena može se posebno zameniti:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` takođe mora biti podržan od strane operativnog sistema servera. `$cli_language` kontroliše komande koje se pokreću van pretraživača. Za dijagnozu, `$language_debug = true` upisuje informacije o jeziku i lokalitetu u dnevnik grešaka; ponovo ga onemogućite nakon rešavanja problema.

## Dodajte ili održavajte jezik aplikacije

Engleska datoteka je referenca i rezervni. Da biste kreirali jezik čiji je otkriveni token `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

onda:

1. Zadržite početnu liniju PHP i svaki taster `$vocab`.
2. Prevedite vrednosti stringova, a ne imena tokena.
3. Sačuvajte datoteku kao UTF-8.
4. Nemojte koristiti HTML entitete osim `&nbsp;`; direktno upišite UTF-8 znakove.
5. Sačuvajte markere zamene i namerno označavanje.
6. Potvrdite sintaksu PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Proverite kompletnost

Uklonite stare kopije datoteke `checklang.php` iz veb direktorijuma.

Pokrenite `check_language.php` na probnoj kopiji. Pristup imaju samo administratori navedeni u `$auth['check_language_users']`.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Izaberite jezik i probno pokrenite ažuriranje datoteka bez upisa. Proverite da li ima duplih ključeva pre čuvanja izmena. Ažuriranje čuva original kao `lang.xx.old`.

## Prevedite stranicu pomoći u aplikaciji

Tekst pomoći ne dolazi sa `$vocab`. Čuva se odvojeno:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Izaberite sufiks bez donje crte:

```php
$faqfilelang = 'de';
```

Starije vrednosti kao što je `'_de'` su prihvaćene radi kompatibilnosti, ali su zastarele. Podešavanje je nezavisno od jezika pretraživača, pa proverite da li izabrana česta pitanja odgovara ciljanoj publici. Lokalne izmene isporučenih datoteka sa čestim pitanjima moraju biti snimljene i ponovo primenjene ili spojene tokom nadogradnje.

## Prevedite ovaj priručnik

Veb lokacija za dokumentaciju koristi datoteke sa sufiksima:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Engleski je rezervni za dokumentaciju. Ove datoteke ne utiču na korisničko sučelje aplikacije MRBS ili njegovu stranicu pomoći.

## Tok rada bezbedan nadogradnjom

1. Stavite formulaciju samo za sajt u `$vocab_override`.
2. Čuvajte listu lokalno održavanih jezika i datoteka sa čestim pitanjima.
3. Uporedite novu `lang.en` sa prethodnom verzijom za dodate ili promenjene tokene.
4. Pokrenite `php -l` na svakoj promenjenoj jezičkoj datoteci.
5. Pokrenite `check_language.php` na ograničenoj razvojnoj instanci.
6. Pregledajte izmene u čestim pitanjima zasebno.
7. Testirajte sve aktivne jezike pre primene.

## Kontrolna lista za verifikaciju

- Otkrivanje pretraživača i prinudna podrazumevana podešavanja biraju očekivani jezik.
- Tokeni koji nedostaju vraćaju se na razumljiv engleski.
- Navigacija, obrasci, greške, odobrenja i stranice administracije se prikazuju ispravno.
- `%s`, `%d` i pozicioni markeri dobijaju prave vrednosti.
- Datumi, vremena, dani u nedelji i vremenske zone koriste predviđeni lokalitet.
- Predmeti i tela e-pošte, izveštaji, izvozi i poslovi komandne linije koriste predviđeni jezik.
- Prilagođena polja, tipovi rezervacija, čuvari mesta i poruke o validaciji se prevode.
- Stranica pomoći koristi očekivanu datoteku `site_faq`.
- Dnevnici ne sadrže trajno otklanjanje grešaka u jeziku ili osetljive vrednosti obrasca.
