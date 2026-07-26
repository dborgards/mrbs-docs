# Bestillingspolitikker

Bookingpolitik er primært konfigureret pr. område. Brug det til at udtrykke operationelle regler i stedet for at stole på, at brugerne husker dem.

## Tidsgrænser

Områder kan definere:

- minimum og maksimum varsel for oprettelse af en reservation;
- minimum og maksimum varsel for sletning af en reservation;
- maksimal reservationsvarighed;
- tidligste og seneste tilladte reservationsdato;
- tilladte hverdage og helligdage; og
- når booking åbner i periodetilstand.

## Brugsgrænser

MRBS kan begrænse en brugers antal reservationer eller samlede bookede tid over en dag, uge, måned, år eller alle fremtidige reservationer.

Grænser findes på området og globalt. Dokumenter den resulterende politik for brugere, især når flere grænser gælder på én gang.

## Samtidige bookinger

Som standard kan et værelse ikke indeholde overlappende reservationer. Yderligere politik kan forhindre en bruger i at holde samtidige reservationer på tværs af værelser eller områder.

## Godkendelse

Når godkendelse er aktiveret, gennemgår ansvarlige administratorer reservationer, før de bliver godkendt. Konfigurer underretningsmodtagere, og bekræft, at afventende reservationer er synlige for de rigtige personer.

## Administratoradfærd

Administratorer omgår traditionelt nogle politikker. MRBS 1.12.2 inkluderer konfiguration, der kræver, at administratorer også overholder reservationspolitikken.

Brug dette, når politik repræsenterer en reel drifts- eller sikkerhedsbegrænsning snarere end en bekvemmelighedsregel.

## Politikfritagelser

Specifikke bookingtyper kan undtages fra udvalgte grænser. Hold undtagelserne snævre og dokumenter, hvorfor de eksisterer.

## Test grænsetilfældene

For hver vigtig regel, test:

- nøjagtigt ved den tilladte grænse;
- lige uden for grænsen;
- en tilbagevendende serie;
- en flerdages reservation;
- en normal bruger;
- en administrator; og
- en booking flyttet mellem områder.