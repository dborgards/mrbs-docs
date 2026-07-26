# Første opsætning

Udfør disse trin, før du åbner MRBS for almindelige brugere.

## Opret den første administrator

Standardgodkendelsesmetoden er `db`. På en ny installation beder MRBS dig om at oprette den første administratorkonto.

Brug en unik konto med en stærk adgangskode. Opret separate ikke-administratorkonti til normale bookinger i stedet for at bruge administratorkontoen til det daglige arbejde.

Hvis du valgte en anden godkendelsesbackend, skal du definere dens administratortilknytning, før du fortsætter. Se [Autentificering](../authentication/index.md).

## Opret et område

Et **område** grupperer værelser, der deler en placering, tidsplan eller reservationspolitik. Eksempler omfatter en bygning, kontor, campus eller samling af udstyr.

1. Log ind som administrator.
2. Åbn **Værelser**.
3. Tilføj et område.
4. Indstil dens tidszone, åbningstider, tidsopløsning og bookingpolitik.
5. Gem området.

Områdeindstillinger, der er gemt i databasen, gælder for dette område. Ændringer til `areadefaults.inc.php` eller tilsvarende tilsidesættelser påvirker kun områder, der oprettes senere.

## Opret et rum

Hver reserveret ressource er repræsenteret som et rum.

1. Åbn området fra **Rooms**.
2. Tilføj et værelse.
3. Giv det et klart navn og beskrivelse.
4. Tilføj kontaktoplysninger eller en administratoradresse, hvis det kræves.
5. Red rummet.

Lokaler kan repræsentere mere end fysiske mødelokaler – for eksempel køretøjer, udstyr, skriveborde eller undervisningslokaler.

## Lav en testbooking

Åbn en kalendervisning, vælg et tilgængeligt tidsrum, og opret en kort testbooking. Bekræft at:

- reservationen vises i det forventede værelse og tidszone;
- en anden overlappende reservation afvises;
- skaberen kan redigere eller slette reservationen;
- en administrator kan administrere det; og
- konfigurerede e-mail-modtagere modtager en besked.

Slet testbookingen, når verifikationen er fuldført.

## Gennemgå installationen

Som administrator skal du åbne **Help** og bekræfte:

- MRBS rapporterer version 1.12.2;
- det forventede databasesystem er forbundet;
- de tilsigtede godkendelses- og sessionsmetoder er aktive;
- servertiden og rummets tidszone er korrekte; og
- nødvendige PHP udvidelser er indlæst.

Gennemgå derefter:

- [Sikkerhed](../operations/security.md)
- [Brugere og tilladelser](../admin-guide/users-and-permissions.md)
- [Bestillingspolitikker](../admin-guide/booking-policies.md)
- [E-mail notifikationer](../admin-guide/email.md)