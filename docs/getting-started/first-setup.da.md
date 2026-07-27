# Første opsætning

Udfør disse trin, før du åbner MRBS for almindelige brugere.

## Opret den første administrator

Standardmetoden til autentificering er `db`. I en ny installation beder MRBS dig om at oprette den første administratorkonto.

Brug en unik konto med en stærk adgangskode. Opret separate ikke-administratorkonti til normale bookinger i stedet for at bruge administratorkontoen til det daglige arbejde.

Hvis du har valgt en anden autentificeringsmetode, skal du definere dens administratortilknytning, før du fortsætter. Se [Autentificering](../authentication/index.md).

## Opret et område

Et **område** samler lokaler, der har fælles placering, tidsplan eller bookingregler. Det kan for eksempel være en bygning, et kontor, en campus eller en samling udstyr.

1. Log ind som administrator.
2. Åbn **Rum**.
3. Tilføj et område.
4. Indstil områdets tidszone, åbningstider, tidsopløsning og bookingregler.
5. Gem området.

Områdeindstillinger, der er gemt i databasen, gælder for dette område. Ændringer til `areadefaults.inc.php` eller tilsvarende tilsidesættelser påvirker kun områder, der oprettes senere.

## Opret et lokale

Hver ressource, der kan bookes, repræsenteres som et lokale.

1. Åbn området under **Rum**.
2. Tilføj et lokale.
3. Giv det et klart navn og beskrivelse.
4. Tilføj kontaktoplysninger eller en administratoradresse, hvis det kræves.
5. Gem lokalet.

Lokaler kan repræsentere mere end fysiske mødelokaler – for eksempel køretøjer, udstyr, skriveborde eller undervisningslokaler.

## Lav en testbooking

Åbn en kalendervisning, vælg et ledigt tidsrum, og opret en kort testbooking. Kontrollér, at:

- bookingen vises i det forventede lokale og den forventede tidszone;
- en anden overlappende booking afvises;
- den, der oprettede bookingen, kan redigere eller slette den;
- en administrator kan administrere den;
- konfigurerede e-mail-modtagere modtager en besked.

Slet testbookingen, når verifikationen er fuldført.

## Gennemgå installationen

Åbn **Hjælp** som administrator, og kontrollér:

- MRBS rapporterer version 1.12.2;
- det forventede databasesystem er forbundet;
- de tilsigtede autentificerings- og sessionsmetoder er aktive;
- servertiden og rummets tidszone er korrekte; og
- de nødvendige PHP-udvidelser er indlæst.

Gennemgå derefter:

- [Sikkerhed](../operations/security.md)
- [Brugere og tilladelser](../admin-guide/users-and-permissions.md)
- [Bookingregler](../admin-guide/booking-policies.md)
- [E-mailnotifikationer](../admin-guide/email.md)
