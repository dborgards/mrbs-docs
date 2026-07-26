# Bereiche und Räume

Bereiche und Räume bilden den Kern einer MRBS-Installation.

## Hierarchie planen

Verwenden Sie einen Bereich für Ressourcen mit gemeinsamem Planungsverhalten.
Sinnvolle Grenzen sind:

- Gebäude oder Campus;
- Zeitzone;
- Abteilung mit eigenen Administratoren;
- Zeitplan oder Zeitraster; oder
- gemeinsame Buchungs- und Datenschutzregeln.

Räume stehen für die einzelnen buchbaren Ressourcen.

## Bereichseinstellungen

Die Bereichsverwaltung steuert unter anderem:

- Zeitzone;
- zeit- oder periodenbasierte Planung;
- Öffnungs- und Schließzeiten;
- Zeitraster und Standarddauer;
- Vorausbuchungs- und Stornierungsfristen;
- maximale Dauer und Nutzungslimits;
- Datenschutz;
- Freigabe, Erinnerungen und Bestätigung;
- Registrierung; sowie
- Standard-Buchungstyp.

Einstellungen vorhandener Bereiche werden in der Datenbank gespeichert.

!!! important

    `areadefaults.inc.php` liefert nur Vorgaben für **neue** Bereiche. Eine
    Änderung aktualisiert bestehende Bereiche nicht. Bearbeiten Sie diese unter
    **Räume**.

## Raumeinstellungen

Jeder Raum benötigt einen eindeutigen, erkennbaren Namen. Die Beschreibung kann
Kapazität, Ausstattung, Barrierefreiheit oder Standortanweisungen enthalten.

Administratorkontakte dienen für Benachrichtigungen und delegierte Verwaltung.
Adressen müssen aktuell bleiben, besonders wenn Bereichs- oder
Raumadministratoren Buchungsnachrichten erhalten.

## Periodenmodus

Der Periodenmodus ersetzt Uhrzeiten durch benannte Abschnitte wie Schulstunden
oder Schichten. Definieren Sie die Perioden in der Konfiguration, bevor Sie
einen entsprechenden Bereich anlegen oder ändern.

Änderungen an einem produktiven Zeitplan können die Darstellung vorhandener
Buchungen beeinflussen. Größere Änderungen vorher planen und testen.

## Eigene Raumfelder

MRBS kann zusätzliche Datenbankspalten eines Raums anzeigen. Dafür sind eine
Schemaänderung und Konfiguration von Beschriftungen oder Auswahllisten nötig.

Sichern Sie zuerst die Datenbank und folgen Sie
[Eigene Felder](custom-fields.md) für MRBS 1.12.2.
