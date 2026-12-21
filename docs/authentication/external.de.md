# Externe Identitätsanbieter

MRBS 1.14.0 lässt sich mit mehreren Identitätssystemen verbinden. Verwenden Sie
vorzugsweise die in Ihrer Organisation bereits betriebene und unterstützte
Methode.

## CAS

CAS-Host, Port, Kontext und Pfad zu einem vertrauenswürdigen CA-Zertifikat:

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Serverprüfung in Produktion aktiviert lassen.

## SAML

SAML nutzt eine vorhandene SimpleSAMLphp-Installation. Absoluten Pfad,
Authentifizierungsquelle und Attributzuordnung konfigurieren:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Eine unveränderliche, eindeutige Identität auf den MRBS-Benutzernamen abbilden.
Fehlende und geänderte Attribute ebenso testen wie den Erfolgsfall.

## WordPress und Joomla

Diese Methoden laden das umgebende CMS und nutzen dessen Konten und Rollen.
Relativen Installationspfad konfigurieren und Benutzer- sowie Adminrollen
explizit zuordnen.

CMS-Upgrades können die Integration beeinflussen. MRBS-Anmeldung danach testen.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

Die Wix-Integration nutzt einen Site-API-Schlüssel und Badge- oder
Profilinformationen. Zugangsdaten nicht ins Repository aufnehmen und nur
minimale Berechtigungen vergeben.

## Externe Datenbank

`db_ext` liest Benutzer aus einer separaten SQL-Datenbank. Wenn möglich ein
dediziertes Nur-Lese-Konto und das richtige Passwortformat verwenden.

## Externes Programm

Die Methode `ext` übergibt die Authentifizierung an ein konfiguriertes
Programm. Programm und Argumente sicherheitskritisch behandeln,
Shell-Interpolation vermeiden, Dateirechte begrenzen und Passwörter nie
protokollieren.

Bei `ext` und `nw` Argumente mit Leerzeichen als Array übergeben. Die Anwendung
trennt Zeichenketten an Leerraum und wertet Shell-Anführungszeichen nicht aus.

Die Programmpfade sind Beispiele. Den absoluten Pfad und die Argumente an das
eigene Programm anpassen. Der Rückgabewert 0 bedeutet Erfolg. Bei NetWare
ergänzt die Anwendung den Benutzernamen selbst und übergibt das Passwort über die
Standardeingabe.

**`ext`**

```php
$auth['type'] = 'ext';
$auth['prog'] = '/usr/local/bin/check-user';
$auth['params'] = ['/etc/room service/users', '#USERNAME#', '#PASSWORD#'];
```

**`nw`** · `-S … -U username` · STDIN (`password`)

```php
$auth['type'] = 'nw';
$auth['prog'] = '/usr/local/bin/check-netware';
$auth['params'] = ['Server A'];
```

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md)

## POP3

POP3 mit USER/PASS erfordert standardmäßig eine verschlüsselte Verbindung.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Einführungsprüfliste

- TLS des Identitätsanbieters prüfen.
- Administratoren explizit zuordnen.
- Abmeldung und Sitzungsablauf testen.
- Deaktivierte und gelöschte Benutzer testen.
- Verhalten bei Ausfall des Anbieters definieren.
- Wiederherstellungsweg für Konfigurationsfehler bereithalten.
