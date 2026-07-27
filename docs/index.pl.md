---
hide:
  - navigation
  - toc
---

# Rezerwacja sal konferencyjnych bez papierowych formularzy

MRBS to bezpłatna aplikacja internetowa służąca do rezerwacji sal konferencyjnych i innych współdzielonych zasobów. Niniejsza instrukcja dotyczy **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Zainstaluj MRBS**

    ---

    Przygotuj PHP i bazę danych, zainstaluj aplikację i dokończ wstępną konfigurację.

    [:octicons-arrow-right-24: Zacznij](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Użyj kalendarza**

    ---

    Znajdź salę, twórz rezerwacje i zarządzaj spotkaniami cyklicznymi.

    [:octicons-arrow-right-24: Podręcznik użytkownika](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Uruchom swoją instalację**

    ---

    Skonfiguruj obszary, pokoje, użytkowników, uwierzytelnianie, pocztę e-mail i zasady rezerwacji.

    [:octicons-arrow-right-24: Przewodnik administratora](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Działaj bezpiecznie**

    ---

    Planuj aktualizacje, zabezpiecz wdrożenie, rozwiązuj problemy i konserwuj bazę danych.

    [:octicons-arrow-right-24: Przewodnik operacyjny](operations/security.md)

</div>

## Wybierz swoją ścieżkę

=== „Nowa instalacja”

    1. Sprawdź [wymagania](getting-started/requirements.md).
    2. Postępuj zgodnie z [instrukcja instalacji](getting-started/installation.md).
    3. Wypełnij [pierwsza konfiguracja](getting-started/first-setup.md).

=== „Istniejąca instalacja”

    1. Przeczytaj [przewodnik aktualizacji](operations/upgrading.md).
    2. Utwórz kopię zapasową bazy danych i konfiguracji.
    3. Przejrzyj [Informacje o wersji 1.12.2](reference/release-notes.md).

=== „Muszę coś skonfigurować”

    Zacznij od [przegląd konfiguracji](admin-guide/configuration.md), a następnie użyj [odniesienie do konfiguracji](reference/configuration.md), aby zlokalizować odpowiednie ustawienie.

!!! info „Dokumentacja specyficzna dla wydania”

    W tej instrukcji opisano MRBS 1.12.2. Ustawienia i zachowanie w gałęzi rozwojowej lub w starszych wersjach mogą się różnić.

## Co zapewnia MRBS

- Widoki kalendarza dnia, tygodnia, miesiąca i roku
- Elastyczne rezerwacje cykliczne
- Zapobieganie konfliktom i konfigurowalne zasady rezerwacji
- Wsparcie MySQL i PostgreSQL
- Wiele mechanizmów uwierzytelniania i poziomów dostępu
- Powiadomienia e-mail, raporty i eksport kalendarza
- Wiele języków i konfiguracja według obszaru

MRBS jest rozpowszechniany na licencji GNU General Public License. Kod źródłowy, pliki do pobrania i śledzenie problemów są dostępne pod adresem [Projekt MRBS na GitHubie](https://github.com/meeting-room-booking-system/mrbs-code).
