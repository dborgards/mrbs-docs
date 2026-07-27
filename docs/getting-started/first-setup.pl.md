# Pierwsza konfiguracja

Wykonaj poniższe czynności, zanim udostępnisz MRBS zwykłym użytkownikom.

## Utwórz pierwszego administratora

Domyślna metoda uwierzytelniania to `db`. W przypadku nowej instalacji MRBS prosi o utworzenie pierwszego konta administratora.

Użyj unikalnego konta z silnym hasłem. Utwórz osobne konta niebędące administratorami do normalnych rezerwacji, zamiast używać konta administratora do codziennej pracy.

Jeśli wybrałeś inny moduł uwierzytelniania, przed kontynuowaniem zdefiniuj jego mapowanie administratora. Zobacz [Uwierzytelnianie](../authentication/index.md).

## Utwórz obszar

**obszar** grupuje pokoje, które mają wspólną lokalizację, rozkład jazdy lub zasady rezerwacji. Przykładami mogą być budynek, biuro, kampus lub zbiór sprzętu.

1. Zaloguj się jako administrator.
2. Otwórz **Pokoje**.
3. Dodaj obszar.
4. Ustaw strefę czasową, godziny otwarcia, rozdzielczość czasową i zasady rezerwacji.
5. Zapisz obszar.

Ustawienia obszaru zapisane w bazie danych dotyczą tego obszaru. Zmiany w `areadefaults.inc.php` lub równoważne zastąpienia mają wpływ tylko na obszary utworzone później.

## Utwórz pokój

Każdy zasób, który można zarezerwować, jest reprezentowany jako pokój.

1. Otwórz obszar z **Pokoje**.
2. Dodaj pokój.
3. Nadaj mu jasną nazwę i opis.
4. W razie potrzeby dodaj dane kontaktowe lub adres administratora.
5. Zapisz pokój.

Pokoje mogą reprezentować coś więcej niż tylko fizyczne sale konferencyjne – na przykład pojazdy, sprzęt, biurka lub pomieszczenia dydaktyczne.

## Dokonaj rezerwacji testowej

Otwórz widok kalendarza, wybierz dostępny przedział czasowy i utwórz krótką rezerwację testową. Sprawdź, czy:

- rezerwacja pojawia się w oczekiwanym pokoju i strefie czasowej;
- kolejna nakładająca się rezerwacja zostaje odrzucona;
- twórca może edytować lub usunąć rezerwację;
- administrator może nim zarządzać; i
- skonfigurowani odbiorcy e-maili otrzymają wiadomość.

Usuń rezerwację testową po zakończeniu weryfikacji.

## Przejrzyj instalację

Jako administrator otwórz **Help** i potwierdź:

- MRBS raportuje wersję 1.12.2;
- oczekiwany system baz danych jest podłączony;
- zamierzone metody uwierzytelniania i sesji są aktywne;
- czas serwera i strefa czasowa pokoju są prawidłowe; i
- załadowane są wymagane rozszerzenia PHP.

Następnie przejrzyj:

- [Bezpieczeństwo](../operations/security.md)
- [Użytkownicy i uprawnienia](../admin-guide/users-and-permissions.md)
- [Zasady rezerwacji](../admin-guide/booking-policies.md)
- [Powiadomienia e-mailowe](../admin-guide/email.md)
