# Bezpieczeństwo

Bezpieczeństwo zależy od serwera WWW, PHP, bazy danych, konfiguracji MRBS oraz wybranego dostawcy tożsamości.

## Dbaj o aktualność oprogramowania

Ta wersja usuwa luki XSS w komunikatach importu kalendarza i w widoku wydruku DataTables.

[GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Usuń z katalogu witryny wszystkie stare kopie `checklang.php`.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.13.x → 1.14.0](upgrading.md) · [MRBS Informacje o wersji 1.14.0](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/SECURITY.md)

Zachowaj PHP, bazę danych, serwer WWW i system operacyjny w ramach cyklów życia obsługiwanych dostawców.

## Chroń konfigurację i transport

- Podaj MRBS ponad HTTPS.
- Ogranicz dostęp do `config.inc.php`.
- Trzymaj bazy danych, SMTP, LDAP i poświadczenia API poza kontrolą źródła.
- Sprawdź urządzenia równorzędne i nazwy hostów TLS.
- Zmieniaj dane uwierzytelniające po podejrzeniu ujawnienia.

## Uprawnienia do bazy danych

Użyj dedykowanego konta bazy danych środowiska wykonawczego. Nadaj tylko te uprawnienia, których wymaga aplikacja. Użyj osobnego konta zmieniającego schemat do aktualizacji, jeśli jest to praktyczne pod względem operacyjnym.

Kopie zapasowe zawierają dane rezerwacji i użytkowników i wymagają takiej samej ochrony jak produkcyjna baza danych.

## Dostęp publiczny

Przejrzyj jawnie zachowanie po wylogowaniu się:

- widoczność szczegółów rezerwacji;
- rezerwacje prywatne;
- wyszukiwania i raporty publiczne;
- tryb kiosku;
- eksport kalendarzy; i
- nazwy rejestracyjne.

Użyj `$auth['deny_public_access']`, gdy cały dostęp powinien wymagać sesji.

## Pliki instalacyjne

Nie udostępniaj narzędzi testowych, skryptów SQL, kopii zapasowych, dzienników ani kopii konfiguracji za pośrednictwem serwera WWW. Pliki takie jak `testdata.php` służą do celów testowych i nie mogą pozostać publicznie dostępne.

## Rejestrowanie

Rejestruj błędy operacyjne bez poświadczeń i prywatnych treści rezerwacji. Rejestrowanie poświadczeń jest domyślnie wyłączone i powinno pozostać wyłączone:

```php
$auth['log_credentials'] = false;
```

## Rutynowy przegląd

Regularnie przeglądaj:

- konta administratora;
- kontakty administratorów obszaru i pokoju;
- publiczne klucze raportów;
- tajemnice dostawcy tożsamości;
- przywracanie kopii zapasowych;
- aktualizacje zależności i wersji; i
- dzienniki sieciowe i aplikacji w przypadku nieoczekiwanego dostępu.
