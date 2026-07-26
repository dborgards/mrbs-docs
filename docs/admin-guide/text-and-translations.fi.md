# Teksti ja käännökset

MRBS erottaa sovellussanaston, sivustokohtaisen sanamuodon, ohjesivut ja tämän MkDocs-oppaan. Valitse oikea taso, jotta päivitykset pysyvät hallittavissa.

| Tehtävä | Oikea sijainti |
| --- | --- |
| Nimeä uudelleen yhden asennuksen tarra | `$vocab_override` numerossa `config.inc.php` |
| Lisää tai paranna käyttöliittymän kieli MRBS | `web/lang/lang.<language>` |
| Käännä tai muokkaa sovelluksen sisäistä ohjesivua | `web/site_faq/site_faq_<language>.html` |
| Käännä tämä käsikirja | Kieliliitetiedosto alla `docs/` |

## Ohita yhden sivuston sanamuoto

Älä muokkaa toimitettua kielitiedostoa vain nimetäksesi uudelleen "Huone" tai muuttaaksesi sivuston otsikkoa. Etsi tunnus kohdasta `web/lang/lang.en` ja ohita se:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Hakemistojärjestys on aina kieli, sitten tunnus: `$vocab_override[LANG][TOKEN]`.

Hyödyllisiä sivuston määrittämiä tunnuksia ovat:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Mukautetun kentän tunnukset kuvataan kohdassa [Mukautetut kentät](custom-fields.md). Varaustyyppisissä kuvauksissa käytetään koodia `type.X`, jossa `X` on määritetty tyyppikoodi.

Ohitukset säilyvät päivityksen jälkeen, koska ne ovat sivuston määrityksissä. Tarkista niiden merkitys uudelleen, jos julkaisu muuttaa alkuperäistä merkkiä tai sen kontekstia.

## Säilytä korvausmerkit

Kielimerkkijonot voivat sisältää merkkejä `printf`, kuten `%s`, `%d`, tai sijaintimuotoja, kuten `%1$d`. Säilytä jokainen merkki ja sen tyyppi. Käännös voi järjestää argumentit uudelleen vain sijaintimuodolla.

Säilytä myös tarkoitukselliset HTML-fragmentit, välimerkkien semantiikka ja ympäröivät välilyönnit. Testaa merkkijonoja, joissa lukemat ovat nolla, yksi ja monta tarvittaessa.

## Valitse suorituksen kieli

Oletusarvoisesti MRBS valitsee kielen selaimesta:

```php
$disable_automatic_language_changing = false;
```

Yhden kielen pakottaminen:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Tunnoksen on vastattava saatavilla olevaa tiedostoa `web/lang/lang.*`. Päivämäärien ja aikojen kielivalinta voidaan ohittaa erikseen:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` on myös tuettava palvelimen käyttöjärjestelmän. `$cli_language` ohjaa selaimen ulkopuolella suoritettavia komentoja. Diagnoosia varten `$language_debug = true` kirjoittaa kieli- ja aluetiedot virhelokiin; poista se käytöstä uudelleen vianmäärityksen jälkeen.

## Lisää tai säilytä sovelluskieli

Englanninkielinen tiedosto on viite ja varaosa. Luodaksesi kielen, jonka tunnistettu tunnus on `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Sitten:

1. Säilytä aloitusrivi PHP ja jokainen `$vocab`-avain.
2. Käännä merkkijonoarvot, älä tunnuksen nimiä.
3. Tallenna tiedosto UTF-8-muodossa.
4. Älä käytä HTML-kokonaisuuksia paitsi `&nbsp;`; kirjoittaa UTF-8-merkkejä suoraan.
5. Säilytä korvausmerkit ja tahalliset merkinnät.
6. Vahvista syntaksi PHP.

```console
php -l web/lang/lang.xx
```

MRBS lataa ensin englanninkielisen viitteen ja sitten valitun kielen, joten puuttuvat tunnukset palaavat englanniksi.

### Tarkista täydellisyys

`checklang.php` vertaa kielitiedostoja kieliin `lang.en`. Jos kyseessä on kehitysinstanssi, aseta tai säilytä se verkkohakemistossa MRBS ja avaa:

```text
https://example.invalid/mrbs/checklang.php?lang[]=xx
```

Ilman kielivalintaa se tarjoaa kaikki asennetut kielitiedostot. Valinnainen päivitystoiminto kirjoittaa tiedostoja ja vaatii siksi kirjoitusoikeuden; Vältä tuota tuotannossa ja tarkista luodut muutokset. Rajoita tai poista tämä kehitysapuohjelma julkisesta käyttöönotosta, kun tarkistus on valmis.

Syntaksin tarkistus ja `checklang.php` havaitsevat erilaiset ongelmat: käytä molempia.

## Käännä sovelluksen sisäinen ohjesivu

Ohjeteksti ei tule numerosta `$vocab`. Se säilytetään erikseen:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Valitse pääte ilman alaviivaa:

```php
$faqfilelang = 'de';
```

Vanhemmat arvot, kuten `'_de'`, hyväksytään yhteensopivuuden vuoksi, mutta ne on poistettu käytöstä. Asetus on riippumaton selaimen kielestä, joten testaa, että valittu UKK vastaa kohdeyleisöä. Toimitettujen UKK-tiedostojen paikalliset muokkaukset on tallennettava ja otettava uudelleen käyttöön tai yhdistettävä päivityksen aikana.

## Käännä tämä käsikirja

Dokumentaatiosivusto käyttää päätetiedostoja:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Englanti on dokumentaatiovaraus. Nämä tiedostot eivät vaikuta MRBS-sovelluksen käyttöliittymään tai sen ohjesivuun.

## Päivitysturvallinen työnkulku

1. Lisää vain sivuston sanamuoto kohtaan `$vocab_override`.
2. Pidä luetteloa paikallisesti ylläpidetyistä kieli- ja UKK-tiedostoista.
3. Vertaa uutta `lang.en` aiempaan versioon lisättyjen tai muutettujen tunnuksien osalta.
4. Suorita `php -l` jokaisessa muuttuneessa kielitiedostossa.
5. Suorita `checklang.php` rajoitetussa kehitysesiintymässä.
6. Tarkista UKK-muutokset erikseen.
7. Testaa kaikki aktiiviset kielet ennen käyttöönottoa.

## Vahvistuksen tarkistuslista

- Selaimen tunnistus ja pakotettu oletus valitsevat odotetun kielen.
- Puuttuvat merkit palautuvat ymmärrettäväksi englanniksi.
- Navigointi-, lomakkeet, virheet, hyväksynnät ja hallintasivut näkyvät oikein.
- `%s`, `%d` ja paikkamerkit saavat oikeat arvot.
- Päivämäärät, kellonajat, viikonpäivät ja aikavyöhykkeet käyttävät tarkoitettua aluetta.
- Sähköpostin aiheet ja rungot, raportit, vientityöt ja komentorivityöt käyttävät haluttua kieltä.
- Mukautetut kentät, varaustyypit, paikkamerkit ja vahvistusviestit käännetään.
- Ohje-sivu käyttää odotettua tiedostoa `site_faq`.
- Lokit eivät sisällä pysyviä kielen virheenkorjauksia tai arkaluonteisia lomakearvoja.