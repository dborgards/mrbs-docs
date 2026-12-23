# Aktualizacja

Traktuj aktualizację MRBS jako zaplanowaną zmianę zarówno aplikacji, jak i bazy danych.

## Przed aktualizacją

1. Przeczytaj informacje o wydaniu dla każdej skrzyżowanej wersji.
2. Utwórz kopię zapasową bazy danych i sprawdź, czy można ją przywrócić.
3. Utwórz kopię zapasową `config.inc.php`, niestandardowych motywów, plików często zadawanych pytań dotyczących witryny i innych zmian lokalnych.
4. Zapisz bieżącą konfigurację PHP, bazy danych, uwierzytelniania i poczty.
5. Zaplanuj okno konserwacji systemów produkcyjnych.

!!! warning

    Nie nadpisuj instalacji i załóż, że lokalne zmiany zostaną zachowane. Porównaj swoją konfigurację z nowym przykładem i ponownie zastosuj celowe zastąpienia.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS Informacje o wersji 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sesje oparte na plikach cookie](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Jeśli `$auth['session_cookie']['secret']` nie jest ustawiony, jest pusty lub ma dawną wartość domyślną, MRBS generuje losowy klucz do podpisywania i zapisuje go w bazie danych. Użytkownicy muszą zalogować się ponownie.
- Opcja `$auth['session_cookie']['include_ip']` już działa. Przy wartości domyślnej `true` zmiana adresu IP wymaga ponownego logowania. Wybierz `false` tylko wtedy, gdy częste zmiany adresu utrudniają dostęp.

## 1.14.0 → 1.14.1 {#calendar-url}

**Import kalendarza z adresu URL**

Użyj docelowego adresu URL HTTP lub HTTPS. Nazwa hosta musi wskazywać wyłącznie publiczne adresy IP, a serwer WWW musi mieć z nim bezpośrednie połączenie. MRBS nie podąża za przekierowaniami.

Pobierz kalendarz z intranetu lub adresu prywatnego i zaimportuj go jako plik.

## 1.13.x → 1.14.0

- Usuń z katalogu witryny wszystkie stare kopie `checklang.php`. Uruchom [`check_language.php`](../admin-guide/text-and-translations.md) na kopii testowej. Dostęp mają tylko administratorzy wymienieni w `$auth['check_language_users']`.
- Metoda [`config`](../authentication/index.md) nie zawiera już przykładowych kont. Zdefiniuj własnych użytkowników w `$auth['user']` w pliku `config.inc.php`.
- Logowanie do [LDAP](../authentication/ldap.md) przy użyciu hasła domyślnie wymaga LDAPS lub StartTLS. W razie niepowodzenia StartTLS połączenie jest zawsze odrzucane.
- [POP3](../authentication/external.md#pop3) z USER/PASS domyślnie wymaga szyfrowanego połączenia.
- [SMTP](../admin-guide/email.md) z uwierzytelnianiem domyślnie wymaga TLS. Jeśli `$smtp_settings['secure']` jest puste, używany jest STARTTLS.

!!! warning

    Pozostaw te wyjątki wyłączone. Ich włączenie może ujawnić hasła przesyłane przez sieć.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Przy `db` resetowanie hasła wymaga pełnego publicznego adresu URL w `$url_base` z protokołem, hostem i ścieżką. W przeciwnym razie łącze znika, a żądania wracają do strony logowania.

```php
$url_base = "https://example.org/mrbs";
```

- W przypadku `ext` i `nw` przekaż argumenty ze spacjami w tablicy. Ciągi są dzielone według białych znaków także w cudzysłowach.
- Eksport CSV poprzedza apostrofem tekst zaczynający się od `=`, `+`, `-`, `@`, `TAB`, `CR`. Liczby pozostają bez zmian.
- Usuń `$clipped`. Widok miesiąca nadal używa `$clipped_month`.

[Program zewnętrzny](../authentication/external.md) · [Wyszukiwanie i raporty](../user-guide/search-and-reports.md)

## Zamień pliki aplikacji

Zainstaluj zawartość `web/` w nowym katalogu. Nadpisanie starego może pozostawić nieaktualne pliki.

Zwłaszcza:

- zacznij od nowego `config.inc.php-sample`;
- przenieś wymagane wartości ze starego `config.inc.php`;
- celowo ponownie zastosuj niestandardowe motywy i treść FAQ; i
- nie zastępuj nowych plików domyślnych starymi kopiami.

## Aktualizacja bazy danych

Standardowy schemat pozostaje w wersji 82. Nie uruchamiaj ponownie skryptów instalacyjnych.

MRBS automatycznie aktualizuje obsługiwane schematy historyczne przy pierwszym uruchomieniu aplikacji. Może zażądać poświadczeń bazy danych z uprawnieniami do modyfikowania tabel.

Użyj dedykowanego konta aktualizacji, jeśli normalne konto wykonawcze nie może zmienić schematu.

## Weryfikacja

Sprawdź hosta i ścieżkę w łączu do resetowania hasła. Zarezerwuj tę samą salę na ten sam termin jednocześnie w dwóch sesjach. Tylko jedna rezerwacja powinna się udać.

Po aktualizacji przetestuj:

- logowanie i wylogowywanie;
- dostęp administratora;
- widoki dnia, tygodnia i miesiąca;
- tworzyć, edytować i usuwać;
- rezerwacje cykliczne;
- zatwierdzanie i rejestracja, jeśli jest to możliwe;
- wyszukiwanie, raporty i eksport;
- dostawa e-mailem; i
- ścieżki tła lub integracji, takie jak LDAP, SAML lub login CMS.

Sprawdź stronę administratora **Help** pod kątem oczekiwanych wersji MRBS i schematu.

## Wycofanie

Przywrócenie wymaga zarówno poprzednich plików aplikacji, jak i kopii zapasowej kompatybilnej bazy danych. Przywrócenie tylko plików może spowodować, że stara aplikacja będzie połączona z nowszym schematem.
