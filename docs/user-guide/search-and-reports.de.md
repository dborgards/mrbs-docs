# Suche und Berichte

Mit der Suche finden Benutzer Buchungen. Berichte liefern strukturierte
Ergebnisse für einen Zeitraum und lassen sich exportieren.

## Suche

Verwenden Sie die Suche, wenn Sie einen Teil des Buchungstitels, der
Beschreibung, des Erstellers oder eines anderen indizierten Feldes kennen. Die
Ergebnisse sind seitenweise aufgeteilt; `$search["count"]` bestimmt die
standardmäßige Seitengröße.

Private Felder und Buchungsdetails unterliegen weiterhin der Zugriffskontrolle.

## Berichte

Berichte können gefiltert werden nach:

- Zeitraum;
- Bereich oder Raum;
- Buchungstyp;
- Ersteller;
- Beschreibung oder anderen Buchungsfeldern; sowie
- eigenen Datenbankfeldern.

Der Standardzeitraum beträgt in MRBS 1.14.0 60 Tage.

## Export

Abhängig von Bericht und Konfiguration lassen sich Ergebnisse als CSV,
Tabellendatei oder in weiteren unterstützten Formaten herunterladen.

Kalendereinträge können außerdem als iCalendar-Daten exportiert und mit
Kalenderprogrammen oder anderen Planungssystemen ausgetauscht werden.

Beim CSV-Export erhalten Textwerte mit `=`, `+`, `-`, `@`, `TAB`, `CR` am Anfang
einen vorangestellten Apostroph. Zahlen bleiben unverändert. Nachgelagerte Importe
prüfen.

```text
@team  →  '@team
-12    →  -12
```

## Öffentliche Berichte

Administratoren können ausgewählte Berichte über Berichtsschlüssel und
Positivlisten ohne normale Anmeldung bereitstellen. Standardmäßig ist dies
deaktiviert.

!!! warning

    Öffentliche Berichte können Buchungsinformationen offenlegen. Nur erlaubte
    Bereiche und Räume freigeben, nicht erratbare Schlüssel verwenden und den
    Link vor der Veröffentlichung im abgemeldeten Zustand prüfen.
