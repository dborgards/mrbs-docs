# Oppgradering

Planlegg en MRBS-oppgradering som en applikasjons- og databaseendring.

## Før oppgraderingen

1. Les utgivelsesnotatene for hver versjon som krysses.
2. Sikkerhetskopier databasen og kontroller at den kan gjenopprettes.
3. Sikkerhetskopier `config.inc.php`, egendefinerte temaer, FAQ-filer for nettstedet og andre lokale endringer.
4. Registrer gjeldende PHP, database, autentisering og e-postkonfigurasjon.
5. Planlegg et vedlikeholdsvindu for produksjonssystemer.

!!! warning

    Ikke overskriv installasjonen og anta at lokale endringer vil overleve. Sammenlign konfigurasjonen din med den nye prøven og bruk tilsiktede overstyringer på nytt.

## Erstatt applikasjonsfiler

Installer en ren kopi av den nye utgivelsen. Overfør stedspesifikke filer, ikke gamle applikasjonsfiler.

Spesielt:

- start fra den nye `config.inc.php-sample`;
- overføre nødvendige verdier fra den gamle `config.inc.php`;
- bruke tilpassede temaer og FAQ-innhold på nytt bevisst; og
- ikke erstatt nye standardfiler med gamle kopier.

## Database oppgradering

MRBS oppgraderer støttede historiske skjemaer automatisk når applikasjonen først kjøres. Den kan be om databaselegitimasjon med rettigheter til å endre tabeller.

Bruk en dedikert oppgraderingskonto hvis den vanlige applikasjonskontoen ikke kan endre skjemaet.

## Bekreftelse

Etter oppgradering, test:

- pålogging og utlogging;
- administratortilgang;
- dag-, uke- og månedsvisninger;
- opprette, redigere og slette;
- gjentakende bestillinger;
- godkjenning og registrering der aktivert;
- søk, rapporter og eksport;
- e-postlevering; og
- bakgrunn eller integrasjonsbaner som LDAP, SAML eller CMS-pålogging.

Sjekk administratorens **Hjelp**-siden for de forventede MRBS og skjemaversjonene.

## Tilbakestill

En tilbakestilling krever både de tidligere programfilene og en kompatibel databasesikkerhetskopiering. Hvis du bare gjenoppretter filene, kan det gamle programmet være koblet til et nyere skjema.