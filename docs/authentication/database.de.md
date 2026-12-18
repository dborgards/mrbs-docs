# Datenbank-Authentifizierung

Die Standardmethode `db` speichert Benutzer, Passwort-Hashes, Profilfelder und
Zugriffsstufen in der MRBS-Datenbank.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Erster Administrator

Bei einer leeren Installation fragt MRBS nach dem ersten Administratorkonto.
Danach verwalten Administratoren die Benutzer über die Weboberfläche.

## Benutzerverwaltung

Die Datenbank-Authentifizierung unterstützt:

- Anlegen und Löschen von Benutzern;
- Administrator-Zugriffsstufen;
- Passwortänderung und -zurücksetzung;
- Profilfelder wie Anzeigename und E-Mail; sowie
- Schutz bestimmter Felder vor Benutzeränderungen.

Standardmäßig geschützt sind:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

Diese Option erzwingt eindeutige E-Mail-Adressen. Vor dem Aktivieren die
vorhandenen Konten auf doppelte Adressen prüfen.

```php
$auth['db']['unique_email'] = true;
```

Die Option ist standardmäßig aus. Der Vergleich ignoriert Groß- und
Kleinschreibung. Bei Gmail zählen Punkte vor dem @ nicht, gmail.com und
googlemail.com gelten als gleichwertig. Bei gemeinsam genutzten Adressen lässt
sich das Passwort eines Kontos beim Zurücksetzen nicht für ein weiteres Konto
übernehmen.

## Passwort zurücksetzen

Bei `db` setzt die Passwortwiederherstellung die vollständige öffentliche URL in
`$url_base` voraus, einschließlich Protokoll, Host und Installationspfad. Sonst
fehlt der Link im Anmeldeformular und der direkte Aufruf führt zurück zur
Anmeldung.

```php
$url_base = "https://example.org/mrbs";
```

Dafür sind eine gültige E-Mail-Adresse und korrekt konfigurierter Mailversand
nötig. Der Schlüssel ist zeitlich begrenzt:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Den vollständigen Ablauf testen, bevor er zur Kontowiederherstellung benötigt
wird.

Auch hinter einem Reverse Proxy muss der Link aus der E-Mail zur öffentlichen
Installation führen. Keinen Wert aus einem Anfrage-Header in die Konfiguration
übernehmen. Den Link abgemeldet testen.

## Benutzer löschen

MRBS kann das Löschen von Benutzern verhindern, auf die Buchungen verweisen:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Dies erhält Zuordnung und Berichte. Entscheiden Sie anhand von Aufbewahrungs-
und Datenschutzregeln, ob der Kontodatensatz oder die Löschung personenbezogener
Daten Vorrang hat.

## Betriebshinweise

- Für jede Person ein eigenes Konto verwenden.
- Administratorzugänge nicht teilen.
- Mailversand für Passwortzurücksetzung schützen.
- Administratorkonten regelmäßig prüfen.
- Die Datenbank sichern, da sie den gesamten Identitätsspeicher enthält.
