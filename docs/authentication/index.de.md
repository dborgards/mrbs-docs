# Authentifizierungsmethode auswählen

MRBS trennt zwei Fragen:

1. **Sitzungsmethode:** Wie wird die Identität ermittelt und gespeichert?
2. **Authentifizierungsmethode:** Wie werden Zugangsdaten überprüft?

Voreinstellung:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Cookie-Sitzungen](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Zugriffsstufen

MRBS kennt unbekannte, angemeldete und administrative Benutzer.
Authentifizierung stellt die Identität fest; Konfiguration oder Backend
bestimmen die Zugriffsstufe.

## Verfügbare Methoden in 1.14.2

| Methode | Geeignet wenn |
| --- | --- |
| `db` | MRBS Benutzer und Passwörter selbst verwalten soll |
| `db_ext` | Benutzer in einer anderen SQL-Datenbank liegen |
| `ldap` | LDAP oder Active Directory vorhanden ist |
| `imap`, `imap_php`, `pop3` | Ein Mailserver Zugangsdaten prüft |
| `cas`, `saml` | Eine zentrale Anmeldung betrieben wird |
| `joomla`, `wordpress`, `wix` | Eine bestehende Website-Identität genutzt wird |
| `config` | Eine sehr kleine lokale Benutzerliste genügt |
| `ext` | Ein vertrauenswürdiges externes Programm prüft |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Absichtlich keine Zugangsdaten geprüft werden |

Bei `config` entfallen die Beispielkonten. Eigene Benutzer in `config.inc.php`
unter `$auth['user']` eintragen.

[POP3](external.md#pop3) mit USER/PASS erfordert standardmäßig eine verschlüsselte
Verbindung.

!!! warning

    Eine Methode nicht nur wählen, weil sie leicht zu aktivieren ist.
    Passwortverantwortung, Kontolebenszyklus, Transportsicherheit,
    Administratorzuordnung und Wiederherstellung berücksichtigen.

## Auswahlhilfe

Für eine eigenständige Installation ist
[Datenbank-Authentifizierung](database.md) der übliche Einstieg. Verwaltete
Organisationen sollten ihr vorhandenes [LDAP](ldap.md) oder
[Single Sign-on](external.md) nutzen. `config` für größere oder öffentliche
Installationen vermeiden; `none` nur bei bewusst unbeschränkten Buchungen.

## Vor der Einführung testen

Vor der Freigabe erfolgreiche und fehlgeschlagene Anmeldung, Abmeldung,
Sitzungsablauf, deaktivierte Konten, Administratorzuordnung und den Ausfall des
Identitätsanbieters testen.

Einen Wiederherstellungsweg dokumentieren, damit ein Konfigurationsfehler nicht
alle Administratoren dauerhaft aussperrt.
