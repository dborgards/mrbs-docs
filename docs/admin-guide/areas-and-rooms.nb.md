# Områder og rom

Områder og rom er kjernen i en MRBS installasjon.

## Planlegg hierarkiet

Bruk et område for ressurser som deler planleggingsatferd. Gode områdegrenser inkluderer:

- en bygning eller campus;
- en tidssone;
- en avdeling med egne administratorer;
- en tidsplan eller tidsoppløsning; eller
- en felles bestillings- og personvernpolicy.

Bruk rom til de individuelle ressursene folk reserverer.

## Områdeinnstillinger

Områdeadministrasjon kontrollerer innstillinger som:

- tidssone;
- tidsbasert eller periodebasert planlegging;
- åpnings- og stengetider;
- tidslukeoppløsning og standardvarighet;
- vinduer for forhåndsbestilling og kansellering;
- maksimal bestillingsvarighet og bruksgrenser;
- personvern;
- godkjenning, påminnelser og bekreftelse;
- registrering; og
- standard bestillingstype.

Innstillinger lagret for et eksisterende område lagres i databasen.

!!! important

    `areadefaults.inc.php` leverer standardinnstillinger for **nye**-områder. Å endre den oppdaterer ikke eksisterende områder. Rediger eksisterende områder gjennom **Rom**.

## Rominnstillinger

Gi hvert rom et unikt, gjenkjennelig navn. Beskrivelser kan inkludere kapasitet, utstyr, tilgjengelighet eller plasseringsinstruksjoner.

Administratorkontaktfelt kan brukes til varsling og delegert administrasjon. Hold adressene oppdatert, spesielt når område- eller romadministratorer mottar bestillingsmeldinger.

## Periodemodus

Periodemodus erstatter klokketider med navngitte spor, for eksempel leksjoner eller skift. Definer periodene i konfigurasjonen før du oppretter eller endrer et område som bruker dem.

Endringer i en live timeplan kan påvirke hvordan eksisterende bestillinger vises. Planlegg og test betydelige periodeendringer før de tas i bruk i produksjonen.

## Egendefinerte romfelt

MRBS kan vise flere databasekolonner på rom. Egendefinerte felt krever skjemaendring og konfigurasjon for etiketter eller valgalternativer.

Sikkerhetskopier databasen først og følg de egendefinerte feltreglene i det originale [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/INSTALL.md)-dokumentet for MRBS 1.14.0.