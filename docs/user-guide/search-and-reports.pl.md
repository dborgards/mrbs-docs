# Wyszukiwanie i raporty

Wyszukiwanie ułatwia odnajdywanie rezerwacji. Raporty przedstawiają uporządkowane wyniki z wybranego zakresu dat i można je eksportować.

## Szukaj

Użyj wyszukiwania, jeśli znasz część tytułu rezerwacji, opisu, twórcy lub innego indeksowanego pola. Wyniki są podzielone na strony; domyślny rozmiar strony jest kontrolowany przez `$search["count"]`.

Pola prywatne i szczegóły rezerwacji podlegają kontroli dostępu.

## Raporty

Raporty można filtrować według:

- zakres dat;
- obszar lub pokój;
- rodzaj rezerwacji;
- autor;
- opis lub inne pola rezerwacji; i
- niestandardowe pola dodane do bazy danych.

Domyślny okres raportowania wynosi 60 dni w MRBS 1.13.3.

## Eksport

W zależności od konfiguracji raportu i instalacji wyniki można pobrać w formacie CSV, arkuszu kalkulacyjnym lub w innym obsługiwanym formacie.

Wpisy kalendarza można także eksportować jako dane iCalendar. Jest przeznaczony do wymiany z klientami kalendarza i innymi systemami planowania.

Eksport CSV poprzedza apostrofem tekst zaczynający się od `=`, `+`, `-`, `@`, `TAB`, `CR`. Liczby pozostają bez zmian.

```text
@team  →  '@team
-12    →  -12
```

## Raporty publiczne

Administratorzy mogą udostępniać wybrane raporty bez normalnego uwierzytelniania, korzystając z kluczy raportów i list dozwolonych. Opcja ta jest domyślnie wyłączona.

!!! warning

    Dostęp do raportów publicznych może ujawnić informacje o rezerwacji. Ogranicz dozwolone obszary i pokoje, używaj kluczy, których nie można odgadnąć, i przed opublikowaniem linku zweryfikuj wynik po wylogowaniu się.
