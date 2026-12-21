# Instalacja

Instalacja MRBS składa się z trzech elementów: plików aplikacji, tabel bazy danych oraz konfiguracji witryny.

## 1. Zainstaluj pliki aplikacji

Pobierz wersję MRBS 1.14.0 i rozpakuj ją poza katalogiem głównym. Opublikuj zawartość katalogu `web/` pod adresem URL, pod którym powinien być dostępny katalog MRBS.

Na przykład:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Skonfiguruj serwer WWW tak, aby `/var/www/mrbs` był katalogiem głównym dokumentu aplikacji lub był widoczny jako dedykowana ścieżka.

!!! warning „Opublikuj tylko katalog aplikacji”

    Wydanie zawiera skrypty baz danych i pliki projektów poza `web/`. Nie muszą być one publicznie dostępne.

## 2. Utwórz bazę danych

=== „MySQL lub MariaDB”

    Utwórz bazę danych, a następnie załaduj schemat dostarczony w wydaniu:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Utwórz bazę danych UTF-8 i załaduj schemat PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Przejrzyj `grant.pg.sql`, czy konto bazy danych środowiska wykonawczego wymaga jawnych uprawnień.

Skrypty schematu używają przedrostka tabeli `mrbs_`. Jeśli zmienisz `$db_tbl_prefix`, zastosuj konsekwentnie ten sam przedrostek w schemacie.

## 3. Utwórz konfigurację

Skopiuj przykładowy plik:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Edytuj `config.inc.php` i ustaw przynajmniej strefę czasową i połączenie z bazą danych:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Zapisz `$db_login` i `$db_password` w pliku poza katalogiem głównym witryny. Wczytaj plik w `config.inc.php` za pomocą ścieżki bezwzględnej.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Dla PostgreSQL użyj:

```php
$dbsys = "pgsql";
```

Zezwól na odczyt obu plików tylko kontu serwera WWW i zaufanym administratorom.

Przy `db` resetowanie hasła wymaga pełnego publicznego adresu URL w `$url_base` z protokołem, hostem i ścieżką. W przeciwnym razie łącze znika, a żądania wracają do strony logowania.

## 4. Otwórz MRBS

Odwiedź skonfigurowany adres URL, na przykład:

```text
https://rooms.example.org/
```

Przy domyślnej metodzie uwierzytelniania `db`, MRBS monituje o utworzenie pierwszego administratora. Kontynuuj za pomocą [Pierwsza konfiguracja](first-setup.md).

## Własność konfiguracji

Nie edytuj `systemdefaults.inc.php` ani `areadefaults.inc.php`. Skopiuj tylko te ustawienia, które chcesz zastąpić do `config.inc.php`.

To oddzielenie ma znaczenie podczas aktualizacji:

- `systemdefaults.inc.php` zawiera ustawienia domyślne aplikacji;
- `areadefaults.inc.php` zawiera wartości domyślne dla nowo utworzonych obszarów;
- `config.inc.php` zawiera zastąpienia specyficzne dla instalacji.
