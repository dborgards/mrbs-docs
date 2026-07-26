# Uwierzytelnianie bazy danych

Domyślna metoda `db` przechowuje użytkowników, skróty haseł, pola profili i poziomy dostępu w bazie danych MRBS.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Początkowy administrator

W przypadku pustej instalacji MRBS monituje o podanie pierwszego konta administratora. Następnie administratorzy zarządzają użytkownikami za pośrednictwem interfejsu internetowego.

## Administracja użytkownikami

Uwierzytelnianie bazy danych obsługuje:

- tworzenie i usuwanie użytkowników;
- poziomy dostępu administratora;
- zmiany i resetowanie haseł;
- pola profilu, takie jak nazwa wyświetlana i adres e-mail; i
- ochrona wybranych pól przed zmianami dokonywanymi przez użytkowników.

Domyślne pola chronione to:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

## Resetowanie hasła

Resetowanie hasła zależy od prawidłowego adresu e-mail użytkownika i prawidłowo skonfigurowanej poczty wychodzącej. Klucz resetowania ma ograniczoną żywotność:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Przetestuj cały proces resetowania, zanim zaczniesz na nim polegać w celu odzyskania konta.

## Usuwanie użytkownika

MRBS może zapobiec usunięciu użytkowników, do których odnoszą się rezerwacje:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Może to zachować integralność atrybucji i raportowania. Zdecyduj, czy Twoja polityka przechowywania i prywatności faworyzuje zachowanie historii konta, czy usunięcie danych osobowych.

## Wskazówki operacyjne

- Daj każdej osobie indywidualne konto.
- Nie udostępniaj danych uwierzytelniających administratora.
- Chroń dostarczanie poczty używanej do resetowania hasła.
- Regularnie przeglądaj konta administratorów.
- Utwórz kopię zapasową bazy danych, ponieważ zawiera ona pełny magazyn tożsamości.