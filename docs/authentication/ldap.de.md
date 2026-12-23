# LDAP-Authentifizierung

Die LDAP-Authentifizierung prüft MRBS-Benutzer gegen ein Verzeichnis wie
OpenLDAP oder Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Die PHP-LDAP-Erweiterung muss installiert sein.

## Verbindungseinstellungen

Verzeichnisserver, Protokollversion, Transportsicherheit, Basis-DN und
Suchfilter werden in `config.inc.php` konfiguriert. Relevante LDAP-Vorgaben aus
`systemdefaults.inc.php` übernehmen und dann anpassen.

Für die LDAP-Anmeldung mit Passwort ist standardmäßig LDAPS oder StartTLS
erforderlich. Schlägt StartTLS fehl, bricht der Verbindungsaufbau immer ab.

- LDAPS · `$ldap_host = 'ldaps://ldap.example.org';`
- StartTLS · `$ldap_host = 'ldap://ldap.example.org';` · `$ldap_tls = true;`

Zertifikatskette des Verzeichnisservers installieren und prüfen. Die Prüfung
nicht als Umgehung eines Zertifikatsproblems abschalten.

## Benutzersuche

Der Anmeldename wird über Benutzerattribut und Filter gesucht.
Verzeichnisstrukturen unterscheiden sich, daher testen mit:

- normalem Benutzer;
- Administrator;
- Benutzer außerhalb der erlaubten Organisationseinheit;
- deaktiviertem Konto; sowie
- gültigen Nicht-ASCII-Zeichen im Benutzernamen, falls relevant.

Nach dem Upgrade das Suchkonto am eigenen Verzeichnis testen, auch bei Servern
ohne Active Directory. Benutzerfilter und Gruppenzugehörigkeit getrennt prüfen.
Die Anwendung maskiert Benutzernamen passend zum Suchfilter und zum Distinguished
Name.

[`ldap_escape()`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/lib/MRBS/Auth/AuthLdap.php)
· `LDAP_ESCAPE_FILTER` / `LDAP_ESCAPE_DN`

## Gruppen und Administratoren

MRBS kann Attribute und Gruppenmitgliedschaften zur Identifikation oder
Beschreibung verwenden. Verhalten verschachtelter Gruppen prüfen und
dokumentieren, welche Gruppen MRBS-Administration gewähren.

## Attributzuordnung

Optionale Zuordnungen lesen E-Mail und Anzeigenamen:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Attributnamen und Rückgabeformate unterscheiden sich je LDAP-Implementierung.

## Sicher diagnostizieren

LDAP-Debugoptionen können Verzeichnisdetails offenlegen. Nur kurzzeitig
aktivieren, Ausgabezugriff begrenzen und sofort danach deaktivieren.

Bei fehlgeschlagener Anmeldung zuerst Transport und Zertifikate prüfen, bevor
Filter oder Zugangsdaten geändert werden.
