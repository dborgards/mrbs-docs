# Områder og rum

Områder og rum er kernen i en MRBS installation.

## Planlæg hierarkiet

Brug et område til ressourcer, der deler planlægningsadfærd. Gode områdegrænser omfatter:

- en bygning eller campus;
- en tidszone;
- en afdeling med egne administratorer;
- en tidsplan eller tidsopløsning; eller
- en fælles booking- og privatlivspolitik.

Brug lokaler til de individuelle ressourcer, folk reserverer.

## Områdeindstillinger

Områdeadministration kontrollerer indstillinger som:

- tidszone;
- tidsbaseret eller periodebaseret planlægning;
- åbnings- og lukketider;
- tidsrumsopløsning og standardvarighed;
- forudbestillings- og afbestillingsvinduer;
- maksimal reservationsvarighed og brugsgrænser;
- privatliv;
- godkendelse, påmindelser og bekræftelse;
- registrering; og
- standard bookingtype.

Indstillinger gemt for et eksisterende område gemmes i databasen.

!!! important

    `areadefaults.inc.php` leverer standarder for **nye** områder. Ændring af det opdaterer ikke eksisterende områder. Rediger eksisterende områder gennem **Rooms**.

## Rumindstillinger

Giv hvert værelse et unikt, genkendeligt navn. Beskrivelser kan omfatte kapacitet, udstyr, tilgængelighed eller placeringsinstruktioner.

Administratorkontaktfelter kan bruges til meddelelser og delegeret administration. Hold adresser aktuelle, især når område- eller værelsesadministratorer modtager bookingbeskeder.

## Periodetilstand

Periodetilstand erstatter klokkeslæt med navngivne slots, såsom lektioner eller skift. Definer perioderne i konfigurationen, før du opretter eller ændrer et område, der bruger dem.

Ændringer i en live tidsplan kan påvirke, hvordan eksisterende reservationer vises. Planlæg og test væsentlige periodeændringer, før de anvendes i produktionen.

## Brugerdefinerede rumfelter

MRBS kan vise yderligere databasekolonner på lokaler. Tilpassede felter kræver en skemaændring og konfiguration af etiketter eller valgmuligheder.

Sikkerhedskopier først databasen og følg reglerne for brugerdefinerede felter i det originale `INSTALL` dokument for MRBS 1.12.2.