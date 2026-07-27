# Tilbagevendende bookinger

En tilbagevendende booking opretter en hel serie fra én bookingformular. Det er nyttigt til ugentlige teammøder, månedlige gennemgange, undervisningsforløb og andre regelmæssige arrangementer.

## Lav en serie

Når gentagelse er tilgængelig:

1. Opret en booking som normalt.
2. Aktiver gentagelsesindstillingen.
3. Vælg gentagelsesmønster og interval.
4. Indstil seriens slutdato.
5. Gennemgå de genererede datoer og gem.

De nøjagtige mønstre, der tilbydes, afhænger af den konfigurerede kalendertilstand.

## Månedlige positioner

MRBS skelner mellem en nummereret ugedag og den sidste ugedag i en måned.

- **Femte mandag** opretter kun en forekomst i måneder, der indeholder fem mandage.
- **Sidste mandag** bruger den fjerde mandag, når en måned kun har fire.

Den samme skelnen gør sig gældende, når der tælles tilbage fra slutningen af måneden.

## Konflikter og grænser

Hver genereret forekomst kontrolleres. En serie kan mislykkes, når:

- en eller flere datoer er i konflikt med en eksisterende reservation;
- en forekomst overtræder områdets regler;
- serien overskrider det konfigurerede maksimale antal poster; eller
- den ønskede slutdato er uden for det tilladte reservationsvindue.

MRBS 1.12.2 genererer som standard højst 366 poster. Administratorer kan ændre `$max_rep_entrys`, men bør fastholde en rimelig grænse for at forhindre, at der ved en fejl oprettes meget store serier.

## Skift eller slet en serie

Når du redigerer eller sletter en gentagen reservation, skelner MRBS mellem en enkelt forekomst og serien.

Rediger kun én forekomst ved en undtagelse, for eksempel et flyttet møde. Rediger hele serien, når selve tidsplanen ændres.

!!! warning

    Før du sletter eller væsentligt ændrer en langvarig serie, skal du kontrollere, om individuelle forekomster allerede er blevet ændret. En handling i hele serien kan påvirke flere bookinger end beregnet.
