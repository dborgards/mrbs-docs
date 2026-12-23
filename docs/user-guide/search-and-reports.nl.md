# Zoeken en rapporteren

Zoeken helpt gebruikers boekingen te vinden. Rapporten bieden gestructureerde resultaten voor een datumbereik en kunnen worden geëxporteerd.

## Zoeken

Gebruik zoeken als u een deel van een boekingstitel, beschrijving, maker of ander geïndexeerd veld kent. Resultaten zijn gepagineerd; het standaardpaginaformaat wordt bepaald door `$search["count"]`.

Privévelden en boekingsgegevens blijven onderworpen aan toegangscontrole.

## Rapporten

Rapporten kunnen worden gefilterd op:

- datumbereik;
- gebouw of ruimte;
- boekingstype;
- maker;
- beschrijving of andere boekingsvelden; en
- aangepaste velden toegevoegd aan de database.

De standaardrapportperiode is 60 dagen in MRBS 1.14.2.

## Exporteren

Afhankelijk van het rapport en de installatieconfiguratie kunnen de resultaten worden gedownload als CSV, spreadsheet of andere ondersteunde formaten.

Agenda-items kunnen ook worden geëxporteerd als iCalendar-gegevens. Dit is bedoeld voor uitwisseling met agendaclients en andere planningssystemen.

Bij CSV-export komt er een apostrof voor tekst die begint met `=`, `+`, `-`, `@`, `TAB`, `CR`. Getallen blijven ongewijzigd.

```text
@team  →  '@team
-12    →  -12
```

## Openbare rapporten

Beheerders kunnen geselecteerde rapporten zonder normale authenticatie openbaar maken met behulp van rapportsleutels en toelatingslijsten. Dit is standaard uitgeschakeld.

!!! warning

    Toegang tot openbare rapporten kan boekingsinformatie onthullen. Beperk de toegestane gebouwen en ruimtes, gebruik moeilijk te raden sleutels en controleer het resultaat terwijl u bent uitgelogd voordat u een link publiceert.
