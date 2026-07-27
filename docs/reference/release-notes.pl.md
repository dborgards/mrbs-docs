# MRBS Informacje o wersji 1.12.2

Wersja MRBS 1.12.2 została wydana 26 maja 2026 r. Niniejsza instrukcja została napisana dla tej wersji.

## Bezpieczeństwo

Wydanie zawiera:

- zapobieganie otwartym przekierowaniom;
- poprawki potencjalnych otwartych przekierowań na kilku ścieżkach;
- poprawka otwartego przekierowania w trybie kiosku, oznaczona jako CVE-2026-46688; i
- poprawka dotycząca fałszowania żądań po stronie serwera związana z importem, oznaczona jako CVE-2026-46382.

## Kompatybilność i konserwacja

Godne uwagi zmiany obejmują:

- poprawki zgodności z PHP 8.5;
- poprawione wykrywanie brakujących sterowników PDO;
- rekomendacje dla rozszerzeń `intl` i `mbstring`;
- aktualizacje PHPMailera;
- ulepszenia obsługi ustawień regionalnych i językowych; i
- zaktualizowane dane adresu URL strefy czasowej.

## Udoskonalenia funkcjonalne

Wydanie dodaje lub poprawia:

- komponenty iCalendaru;
- import i eksport pól niestandardowych;
- wartości domyślne dla pól niestandardowych nowego wpisu;
- sortowanie użytkowników bez uwzględniania wielkości liter;
- obsługa zasad rezerwacji dla administratorów; i
- zachowanie kiosku w instalacjach wielostanowiskowych.

Aby zapoznać się z pełną historią zmian, przeczytaj plik `NEWS` dostarczony z MRBS 1.12.2.

!!! note

    Informacje o wydaniu podsumowują zmiany, ale nie zastępują [procedury aktualizacji](../operations/upgrading.md) ani przeglądu lokalnej konfiguracji.
