# Tekst i tłumaczenia

MRBS oddziela słownictwo aplikacji, teksty właściwe dla witryny, strony pomocy oraz niniejszy podręcznik MkDocs. Wybierz odpowiednią warstwę, aby ułatwić późniejsze aktualizacje.

| Zadanie | Prawidłowa lokalizacja |
| --- | --- |
| Zmień nazwę etykiety dla jednej instalacji | `$vocab_override` w `config.inc.php` |
| Dodaj lub ulepsz MRBS język interfejsu użytkownika | `web/lang/lang.<language>` |
| Przetłumacz lub dostosuj stronę pomocy w aplikacji | `web/site_faq/site_faq_<language>.html` |
| Przetłumacz tę instrukcję | Poniżej plik z rozszerzeniem językowym `docs/` |

## Zastąp sformułowanie dla jednej witryny

Nie edytuj dostarczonego pliku językowego jedynie w celu zmiany nazwy „Pokoju” lub tytułu witryny. Znajdź token w `web/lang/lang.en`, a następnie zastąp go:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Kolejność indeksu jest zawsze zgodna z językiem, a następnie tokenem: `$vocab_override[LANG][TOKEN]`.

Przydatne tokeny zdefiniowane w witrynie obejmują:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Tokeny pól niestandardowych opisano w [Pola niestandardowe](custom-fields.md). W opisach typów rezerwacji stosuje się `type.X`, gdzie `X` to skonfigurowany kod typu.

Zastąpienia przetrwają aktualizację, ponieważ znajdują się w konfiguracji lokacji. Sprawdź ponownie ich znaczenie, jeśli wydanie zmienia oryginalny token lub jego kontekst.

## Zachowaj znaczniki podstawień

Ciągi językowe mogą zawierać znaczniki `printf`, takie jak `%s`, `%d`, lub formy pozycyjne, takie jak `%1$d`. Zachowaj każdy znacznik i jego typ. Tłumaczenie może zmienić kolejność argumentów tylko w formie pozycyjnej.

Zachowaj także celowe fragmenty HTML, semantykę interpunkcyjną i otaczające je spacje. Ciągi testowe z liczbą zero, jeden i wiele, jeśli ma to zastosowanie.

Dla liczby mnogiej używaj MessageFormatter z wariantem `other`. Bez `intl` dostępne są tylko `one` dla 1 i `other`.

Komunikaty o limitach rezerwacji, liczbie zapisanych osób i resetowaniu hasła używają teraz MessageFormatter. Starsze wzorce `sprintf` w `$vocab_override` nadal działają, ale przy nazwanych wartościach wywołują ostrzeżenie o przestarzałej składni.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Komunikaty importu o nowych obszarach, salach i liczbie zdarzeń używają teraz MessageFormatter. Składnia apostrofów ICU działa również bez `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Wybierz język środowiska wykonawczego

Domyślnie MRBS wybiera język z przeglądarki:

```php
$disable_automatic_language_changing = false;
```

Aby wymusić jeden język:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Token musi pasować do dostępnego pliku `web/lang/lang.*`. Wybór ustawień regionalnych dla dat i godzin można zastąpić oddzielnie:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` musi być także obsługiwane przez system operacyjny serwera. `$cli_language` steruje poleceniami uruchamianymi poza przeglądarką. Na potrzeby diagnozy `$language_debug = true` zapisuje informacje o języku i ustawieniach regionalnych w dzienniku błędów; wyłącz go ponownie po rozwiązaniu problemu.

## Dodaj lub utrzymaj język aplikacji

Plik w języku angielskim jest plikiem referencyjnym i rezerwowym. Aby utworzyć język, którego wykryty token to `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Następnie:

1. Zachowaj linię otwierającą PHP i każdy klawisz `$vocab`.
2. Tłumacz wartości ciągów, a nie nazwy tokenów.
3. Zapisz plik w formacie UTF-8.
4. Nie używaj jednostek HTML z wyjątkiem `&nbsp;`; napisz bezpośrednio znaki UTF-8.
5. Zachowaj znaczniki podstawień i zamierzone znaczniki.
6. Sprawdź składnię PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Sprawdź kompletność

Usuń z katalogu witryny wszystkie stare kopie `checklang.php`.

Uruchom `check_language.php` na kopii testowej. Dostęp mają tylko administratorzy wymienieni w `$auth['check_language_users']`.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Wybierz język i uruchom próbną aktualizację plików bez zapisu. Przed zapisaniem zmian sprawdź powtarzające się klucze. Podczas aktualizacji oryginał jest zapisywany jako `lang.xx.old`.

## Przetłumacz stronę pomocy w aplikacji

Tekst pomocy nie pochodzi z numeru `$vocab`. Jest przechowywany oddzielnie:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Wybierz przyrostek bez podkreślenia:

```php
$faqfilelang = 'de';
```

Starsze wartości, takie jak `'_de'`, są akceptowane ze względu na zgodność, ale są przestarzałe. Ustawienie jest niezależne od języka przeglądarki, więc sprawdź, czy wybrane często zadawane pytania odpowiadają docelowej grupie odbiorców. Lokalne zmiany w dostarczonych plikach FAQ muszą zostać zarejestrowane i ponownie zastosowane lub scalone podczas aktualizacji.

## Przetłumacz tę instrukcję

Witryna internetowa z dokumentacją wykorzystuje pliki sufiksów:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

Angielski jest dokumentacją zastępczą. Pliki te nie mają wpływu na interfejs użytkownika aplikacji MRBS ani na jej stronę Pomocy.

## Przepływ pracy zapewniający bezpieczną aktualizację

1. Umieść sformułowania dotyczące tylko witryny w `$vocab_override`.
2. Zachowaj listę lokalnie obsługiwanych plików językowych i często zadawanych pytań.
3. Porównaj nowy `lang.en` z poprzednią wersją pod kątem dodanych lub zmienionych tokenów.
4. Uruchom `php -l` na każdym zmienionym pliku językowym.
5. Uruchom `check_language.php` w instancji programistycznej z ograniczeniami.
6. Przejrzyj zmiany w często zadawanych pytaniach osobno.
7. Przed wdrożeniem przetestuj wszystkie aktywne języki.

## Lista kontrolna weryfikacji

- Wykrywanie przeglądarki i wymuszenie domyślnego wyboru oczekiwanego języka.
- Brakujące tokeny wracają do zrozumiałego języka angielskiego.
- Nawigacja, formularze, błędy, zatwierdzenia i strony administracyjne renderują się poprawnie.
- `%s`, `%d` i znaczniki pozycyjne otrzymują właściwe wartości.
- Daty, godziny, dni tygodnia i strefy czasowe korzystają z zamierzonych ustawień regionalnych.
- Tematy i treści wiadomości e-mail, raporty, eksporty i zadania wiersza poleceń używają zamierzonego języka.
- Pola niestandardowe, typy rezerwacji, symbole zastępcze i komunikaty weryfikacyjne są tłumaczone.
- Strona Pomoc korzysta z oczekiwanego pliku `site_faq`.
- Dzienniki nie zawierają trwałego debugowania języka ani poufnych wartości formularzy.
