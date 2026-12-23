# Text și traduceri

MRBS separă vocabularul aplicației, textele specifice site-ului, paginile de ajutor și acest manual MkDocs. Alegeți nivelul potrivit, pentru ca actualizările să rămână ușor de gestionat.

| Sarcină | Locația corectă |
| --- | --- |
| Redenumiți o etichetă pentru o instalare | `$vocab_override` în `config.inc.php` |
| Adăugați sau îmbunătățiți o limbă a interfeței MRBS | `web/lang/lang.<language>` |
| Traduceți sau personalizați pagina de ajutor din aplicație | `web/site_faq/site_faq_<language>.html` |
| Traduceți acest manual | Un fișier cu sufix de limbă de mai jos `docs/` |

## Ignorați formularea pentru un site

Nu editați un fișier de limbă livrat doar pentru a redenumi „Sala” sau pentru a schimba titlul site-ului. Găsiți jetonul în `web/lang/lang.en`, apoi înlocuiți-l:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Ordinea indexului este întotdeauna limba, apoi simbolul: `$vocab_override[LANG][TOKEN]`.

Indicatoarele utile definite de site includ:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Jetoanele cu câmp personalizat sunt descrise în [Câmpuri personalizate](custom-fields.md). Descrierile tipului de rezervare folosesc `type.X`, unde `X` este codul tipului configurat.

Supraviețuirile supraviețuiesc unei actualizări deoarece trăiesc în configurația site-ului. Verificați din nou semnificația lor dacă o lansare modifică simbolul original sau contextul acestuia.

## Păstrați markerii de înlocuire

Șirurile de limbă pot conține marcatori `printf` precum `%s`, `%d` sau forme poziționale precum `%1$d`. Păstrați fiecare marker și tipul acestuia. O traducere poate reordona argumentele numai cu forma pozițională.

De asemenea, păstrați fragmentele HTML deliberate, semantica punctuației și spațiile din jur. Testați șiruri cu numărătoare de zero, unu și multe, acolo unde este cazul.

Folosiți MessageFormatter cu `other` pentru plural. Fără `intl` sunt disponibile doar `one` pentru 1 și `other`.

Mesajele despre limitele rezervărilor, numărul de înscriși și resetarea parolei folosesc acum MessageFormatter. Formatele vechi `sprintf` din `$vocab_override` funcționează în continuare, dar la primirea unor valori denumite apare un avertisment privind sintaxa învechită.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Mesajele de import despre zone și săli noi și numărul de evenimente folosesc acum MessageFormatter. Sintaxa ICU pentru apostrofuri funcționează și fără `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Selectați limba de rulare

În mod implicit, MRBS alege o limbă din browser:

```php
$disable_automatic_language_changing = false;
```

Pentru a forța o limbă:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Jetonul trebuie să se potrivească cu un fișier disponibil `web/lang/lang.*`. Selectarea localității pentru date și ore poate fi înlocuită separat:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` trebuie să fie acceptat și de sistemul de operare al serverului. `$cli_language` controlează comenzile care rulează în afara browserului. Pentru diagnosticare, `$language_debug = true` scrie informații despre limbă și localitate în jurnalul de erori; dezactivați-l din nou după depanare.

## Adăugați sau mențineți o limbă de aplicație

Fișierul în limba engleză este de referință și de rezervă. Pentru a crea o limbă al cărei simbol detectat este `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Apoi:

1. Păstrați linia de deschidere PHP și fiecare cheie `$vocab`.
2. Traduceți valorile șirurilor, nu numele indicativelor.
3. Salvați fișierul ca UTF-8.
4. Nu utilizați entități HTML cu excepția `&nbsp;`; scrie direct caractere UTF-8.
5. Păstrați marcajele de înlocuire și marcarea intenționată.
6. Validați sintaxa PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Verificați caracterul complet

Ștergeți toate copiile vechi ale fișierului `checklang.php` din directorul web.

Rulați `check_language.php` pe o copie de test. Numai administratorii enumerați în `$auth['check_language_users']` au acces.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Selectați limba și simulați actualizarea fișierelor. Verificați cheile duplicate înainte de a salva modificările. Actualizarea salvează originalul ca `lang.xx.old`.

## Traduceți pagina de ajutor din aplicație

Textul de ajutor nu provine de la `$vocab`. Se depozitează separat:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Selectați sufixul fără liniuță:

```php
$faqfilelang = 'de';
```

Valorile mai vechi, cum ar fi `'_de'`, sunt acceptate pentru compatibilitate, dar sunt depreciate. Setarea este independentă de limba browserului, așa că testați dacă întrebările frecvente selectate se potrivesc cu publicul vizat. Modificările locale ale fișierelor FAQ livrate trebuie înregistrate și aplicate din nou sau îmbinate în timpul unei actualizări.

## Traduceți acest manual

Site-ul web de documentație utilizează fișiere sufixe:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Engleza este soluția de rezervă a documentației. Aceste fișiere nu afectează interfața de utilizare a aplicației MRBS sau pagina de ajutor a acesteia.

## Flux de lucru sigur pentru upgrade

1. Puneți formulare numai pentru site în `$vocab_override`.
2. Păstrați o listă de fișiere de limbi și întrebări frecvente întreținute la nivel local.
3. Comparați un nou `lang.en` cu versiunea anterioară pentru jetoanele adăugate sau modificate.
4. Rulați `php -l` pe fiecare fișier de limbă schimbat.
5. Rulați `check_language.php` pe o instanță de dezvoltare restricționată.
6. Consultați separat modificările întrebărilor frecvente.
7. Testați toate limbile active înainte de implementare.

## Lista de verificare pentru verificare

- Detectarea browserului și implicit forțat selectează limba așteptată.
- Jetoanele lipsă revin la o engleză ușor de înțeles.
- Navigarea, formularele, erorile, aprobările și paginile de administrare sunt afișate corect.
- `%s`, `%d` și marcatorii de poziție primesc valorile corecte.
- Datele, orele, zilele lucrătoare și fusurile orare utilizează localitatea dorită.
- Subiectele și corpurile de e-mail, rapoartele, exporturile și joburile din linia de comandă folosesc limba dorită.
- Câmpurile personalizate, tipurile de rezervări, substituenții și mesajele de validare sunt traduse.
- Pagina Ajutor folosește fișierul așteptat `site_faq`.
- Jurnalele nu conțin depanare persistentă a limbajului sau valori de formular sensibile.
