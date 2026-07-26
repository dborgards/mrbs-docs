# Wiederkehrende Buchungen

Wiederkehrende Buchungen erzeugen eine Serie aus einem Buchungsformular. Sie
eignen sich für wöchentliche Besprechungen, Monatsrunden, Unterrichtszeiträume
und andere regelmäßige Termine.

## Serie erstellen

Wenn Wiederholungen verfügbar sind:

1. Eine Buchung normal anlegen.
2. Die Wiederholungsoption aktivieren.
3. Muster und Intervall wählen.
4. Enddatum der Serie festlegen.
5. Erzeugte Termine prüfen und speichern.

Die angebotenen Muster hängen vom konfigurierten Kalendermodus ab.

## Monatliche Positionen

MRBS unterscheidet einen nummerierten Wochentag vom letzten Wochentag im Monat.

- **Fünfter Montag** erzeugt nur in Monaten mit fünf Montagen einen Termin.
- **Letzter Montag** verwendet in Monaten mit nur vier Montagen den vierten.

Dieselbe Unterscheidung gilt beim Rückwärtszählen vom Monatsende.

## Konflikte und Grenzen

Jeder erzeugte Termin wird geprüft. Eine Serie kann scheitern, wenn:

- mindestens ein Termin mit einer vorhandenen Buchung kollidiert;
- ein Termin gegen Bereichsregeln verstößt;
- die Serie die Höchstzahl an Einträgen überschreitet; oder
- das Enddatum außerhalb des erlaubten Buchungszeitraums liegt.

MRBS 1.12.2 erlaubt standardmäßig höchstens 366 erzeugte Einträge.
Administratoren können `$max_rep_entrys` ändern, sollten aber eine praktikable
Grenze gegen versehentlich sehr große Serien beibehalten.

## Serie ändern oder löschen

Beim Bearbeiten oder Löschen unterscheidet MRBS zwischen einem einzelnen Termin
und der Serie.

Für eine Ausnahme, etwa eine verschobene Besprechung, ändern Sie nur den
Einzeltermin. Ändern Sie die Serie, wenn sich der eigentliche Zeitplan ändert.

!!! warning

    Prüfen Sie vor dem Löschen oder einer großen Änderung einer langen Serie,
    ob einzelne Termine bereits verändert wurden. Eine Serienaktion kann mehr
    Buchungen betreffen als beabsichtigt.
