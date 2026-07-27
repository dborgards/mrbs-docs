# Terugkerende boekingen

Terugkerende boekingen maken een reeks van één boekingsformulier. Ze zijn handig voor wekelijkse teamvergaderingen, maandelijkse evaluaties, lesperiodes en andere reguliere evenementen.

## Maak een serie

Wanneer herhaling beschikbaar is:

1. Normaal gesproken maakt u een boeking.
2. Schakel de herhaaloptie in.
3. Kies het herhalingspatroon en het interval.
4. Stel de einddatum van de serie in.
5. Bekijk de gegenereerde datums en sla deze op.

De exacte aangeboden patronen zijn afhankelijk van de geconfigureerde kalendermodus.

## Maandelijkse posities

MRBS maakt onderscheid tussen een genummerde weekdag en de laatste weekdag van een maand.

- Met **Vijfde maandag** wordt alleen een gebeurtenis gemaakt in maanden die vijf maandagen bevatten.
- **Laatste maandag** gebruikt de vierde maandag wanneer een maand slechts vier maandagen telt.

Hetzelfde onderscheid geldt bij het terugtellen vanaf het einde van de maand.

## Conflicten en grenzen

Elke gegenereerde gebeurtenis wordt gecontroleerd. Een serie kan mislukken als:

- één of meerdere data conflicteren met een bestaande boeking;
- een gebeurtenis is in strijd met een gebiedsbeleid;
- de serie overschrijdt het geconfigureerde maximale aantal vermeldingen; of
- de gevraagde einddatum valt buiten het toegestane boekingsvenster.

MRBS 1.12.2 is standaard ingesteld op maximaal 366 gegenereerde vermeldingen. Beheerders kunnen `$max_rep_entrys` wijzigen, maar moeten een praktische limiet aanhouden om onbedoelde grote reeksen te voorkomen.

## Wijzig of verwijder een serie

Bij het bewerken of verwijderen van een herhaalde boeking maakt MRBS onderscheid tussen een enkele gebeurtenis en de reeks.

Gebruik een eenmalige wijziging voor een uitzondering, zoals een verplaatste vergadering. Wijzig de serie als het schema zelf is gewijzigd.

!!! warning

    Voordat u een langlopende reeks verwijdert of substantieel wijzigt, moet u controleren of individuele exemplaren al zijn gewijzigd. Een seriebrede actie kan meer boekingen beïnvloeden dan de bedoeling was.
