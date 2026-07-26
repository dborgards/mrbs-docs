# Ersteinrichtung

## Ersten Administrator anlegen

Die voreingestellte `db`-Authentifizierung fordert bei einer leeren
Installation zur Erstellung des ersten Administratorkontos auf. Für tägliche
Buchungen sollte ein separates normales Benutzerkonto verwendet werden.
Bei einem anderen Backend zuerst die Administratorzuordnung konfigurieren.
Siehe [Authentifizierung](../authentication/index.md).

## Bereich anlegen

Ein **Bereich** gruppiert Räume mit gemeinsamer Zeitzone, Öffnungszeit oder
Buchungsregel.

1. Als Administrator anmelden.
2. **Räume** öffnen.
3. Einen Bereich hinzufügen.
4. Zeitzone, Zeitraster, Öffnungszeiten und Regeln festlegen.
5. Speichern.

Einstellungen bestehender Bereiche werden in der Datenbank gespeichert.
Änderungen an den Voreinstellungen wirken nur auf danach neu angelegte
Bereiche.

## Raum anlegen

1. Den Bereich unter **Räume** öffnen.
2. Einen Raum hinzufügen.
3. Eindeutigen Namen und hilfreiche Beschreibung eintragen.
4. Bei Bedarf Kontakt oder Administratoradresse ergänzen.
5. Speichern.

Räume können auch Fahrzeuge, Geräte, Arbeitsplätze oder Lehrräume darstellen.

## Testbuchung erstellen

Eine kurze Buchung erstellen und prüfen:

- richtige Zeitzone und richtiger Raum;
- Ablehnung einer überschneidenden Buchung;
- Bearbeiten und Löschen durch den Ersteller;
- Verwaltung durch einen Administrator; und
- Versand konfigurierter E-Mails.

Die Testbuchung anschließend löschen.

## Installation prüfen

Auf **Hilfe** Version 1.12.2, Datenbanksystem, Authentifizierung,
Sitzungsmethode, Serverzeit, Raumzeitzone und PHP-Erweiterungen prüfen.

Danach lesen:

- [Sicherheit](../operations/security.md)
- [Benutzer und Berechtigungen](../admin-guide/users-and-permissions.md)
- [Buchungsregeln](../admin-guide/booking-policies.md)
- [E-Mail-Benachrichtigungen](../admin-guide/email.md)
