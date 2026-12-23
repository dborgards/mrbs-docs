# Testua eta itzulpenak

MRBSk aplikazioaren hiztegia, gunearen formulazio bereziak, Laguntza-orriak eta MkDocs eskuliburu hau bereizten ditu. Aukeratu geruza egokia, bertsio-berritzeak kudeagarriak izan daitezen.

| Zeregin | Kokapen zuzena |
| --- | --- |
| Aldatu etiketa baten izena instalazio batean | `$vocab_override` `config.inc.php` fitxategian |
| Gehitu edo hobetu MRBS UI hizkuntza bat | `web/lang/lang.<language>` |
| Itzuli edo pertsonalizatu aplikazioko Laguntza orria | `web/site_faq/site_faq_<language>.html` |
| Itzuli eskuliburu hau | `docs/` azpian hizkuntza-atzizkia duen fitxategi bat |

## Gainidatzi gune baten testua

Ez editatu bidalitako hizkuntza-fitxategi bat "Gela" izena aldatzeko edo gunearen izenburua aldatzeko. Bilatu tokena `web/lang/lang.en`-n, eta, ondoren, baliogabetu:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Indize-ordena beti hizkuntza da, gero tokena: `$vocab_override[LANG][TOKEN]`.

Guneak definitutako token erabilgarriak hauek dira:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Eremu pertsonalizatuko tokenak [Eremu pertsonalizatuak](custom-fields.md) atalean deskribatzen dira. Erreserba motako deskribapenek `type.X` erabiltzen dute, non `X` konfiguratutako motaren kodea den.

Gainidazketak mantendu egiten dira bertsio-berritzean, gunearen konfigurazioan baitaude. Egiaztatu berriro haien esanahia bertsio batek jatorrizko tokena edo testuingurua aldatzen badu.

## Gorde ordezkapen-markak

Hizkuntza-kateek `printf` markatzaileak izan ditzakete, hala nola `%s`, `%d`, edo `%1$d` bezalako posizio-formak. Kontserba ezazu markatzaile bakoitza eta bere mota. Itzulpen batek posizio formarekin soilik berrantola ditzake argumentuak.

Era berean, gorde nahita HTML zatiak, puntuazio-semantika eta inguruko espazioak. Probatu kateak zero, bat eta askoren zenbaketarekin, hala badagokio.

Pluraletarako erabili MessageFormatter eta sartu `other`. `intl` gabe `one` (1) eta `other` bakarrik daude.

Erreserba-mugei, izen-emate kopuruari eta pasahitza berrezartzeari buruzko mezuek MessageFormatter erabiltzen dute orain. `$vocab_override` aldagaiko `sprintf` eredu zaharrek funtzionatzen dute oraindik, baina izendun balioekin sintaxi zaharkituaren abisua ematen dute.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Eremu eta gela berriei eta gertaera kopuruari buruzko inportazio-mezuek MessageFormatter erabiltzen dute orain. ICUren apostrofoen sintaxiak `intl` gabe ere funtzionatzen du.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Hautatu exekuzio-denborako hizkuntza

Lehenespenez, MRBSk arakatzailearen ezarpenen arabera aukeratzen du hizkuntza:

```php
$disable_automatic_language_changing = false;
```

Hizkuntza bat behartzeko:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Tokenak erabilgarri dagoen `web/lang/lang.*` fitxategi batekin bat etorri behar du. Data eta orduetarako tokiko aukeraketa bereizita baliogabe daiteke:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` zerbitzariaren sistema eragileak ere onartu behar du. `$cli_language` arakatzailetik kanpo exekutatzen diren komandoak kontrolatzen ditu. Diagnostikoa egiteko, `$language_debug = true` hizkuntza eta tokiko informazioa idazten du erroreen erregistroan; desgaitu berriro arazoak konpondu ondoren.

## Gehitu edo mantendu aplikazioaren hizkuntza

Ingelesezko fitxategia erreferentzia eta ordezko hizkuntza da. Identifikatzailea `xx` duen hizkuntza bat sortzeko:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Orduan:

1. Mantendu PHP hasierako lerroa eta `$vocab` tekla bakoitza.
2. Itzuli kate-balioak, ez token-izenak.
3. Gorde fitxategia UTF-8 gisa.
4. Ez erabili HTML entitateak `&nbsp;` izan ezik; idatzi UTF-8 karaktereak zuzenean.
5. Gorde ordezkapen-markak eta nahita marka.
6. Egiaztatu PHP sintaxia.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Egiaztatu osotasuna

Kendu `checklang.php` fitxategiaren kopia zaharrak web-direktoriotik.

Exekutatu `check_language.php` probako kopia batean. `$auth['check_language_users']` zerrendako administratzaileek soilik dute sarbidea.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Aukeratu hizkuntza eta simulatu fitxategien eguneratzea. Aldaketak gorde aurretik, bilatu gako bikoiztuak. Eguneratzeak jatorrizkoa `lang.xx.old` izenarekin gordetzen du.

## Itzuli aplikazioko Laguntza orria

Laguntza-testua ez dator `$vocab`-tik. Bereiz gordetzen da:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Hautatu atzizkia azpimarrarik gabe:

```php
$faqfilelang = 'de';
```

`'_de'` bezalako balio zaharragoak bateragarritasunerako onartzen dira baina zaharkituta daude. Ezarpena arakatzailearen hizkuntzatik independentea da, beraz, probatu hautatutako FAQ-ak nahi den publikoarekin bat datozela. Bidaltzen diren FAQ fitxategien tokiko aldaketak berritze batean grabatu eta berriro aplikatu edo batu egin behar dira.

## Itzuli eskuliburu hau

Dokumentazio-webguneak hizkuntza-atzizkia duten fitxategiak erabiltzen ditu:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Ingelesa dokumentazioaren ordezkoa da. Fitxategi hauek ez diote eragiten MRBS aplikazioaren interfazeari edo bere Laguntza-orrian.

## Berritze-lan-fluxu segurua

1. Jarri gunerako soilik hitza `$vocab_override`-n.
2. Gorde lokalean mantentzen diren hizkuntza eta FAQ fitxategien zerrenda.
3. Konparatu `lang.en` berri bat aurreko bertsioarekin gehitutako edo aldatutako tokenetarako.
4. Exekutatu `php -l` aldatutako hizkuntza-fitxategi guztietan.
5. Exekutatu `check_language.php` garapen mugatuko instantzia batean.
6. Berrikusi ohiko aldaketak bereizita.
7. Probatu hizkuntza aktibo guztiak zabaldu aurretik.

## Egiaztapen-zerrenda

- Arakatzailea hautematea eta behartutako lehenetsia hautatzen dute espero den hizkuntza.
- Falta diren tokenak ingeles ulergarrira itzultzen dira.
- Nabigazioa, inprimakiak, akatsak, onespenak eta administrazio-orriak behar bezala errendatzen dira.
- `%s`, `%d` eta posizio-markak balio egokiak jasotzen dituzte.
- Datek, orduek, astegunek eta ordu-eremuek aurreikusitako lokalizazioa erabiltzen dute.
- Posta elektronikoaren gai-lerroek eta gorputzek, txostenek, esportazioek eta komando-lerroko lanek aurreikusitako hizkuntza erabiltzen dute.
- Eremu pertsonalizatuak, erreserba motak, leku-markak eta baliozkotze-mezuak itzultzen dira.
- Laguntza-orriak espero den `site_faq` fitxategia erabiltzen du.
- Erregistroek ez dute hizkuntza-arazketa iraunkorrik edo inprimaki-balio sentikorrik.
