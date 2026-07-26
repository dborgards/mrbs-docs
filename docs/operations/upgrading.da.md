# Opgradering

Planlæg en MRBS-opgradering som en applikations- og databaseændring.

## Før opgraderingen

1. Læs udgivelsesbemærkningerne for hver version, der krydses.
2. Sikkerhedskopier databasen og kontroller, at den kan gendannes.
3. Sikkerhedskopier `config.inc.php`, brugerdefinerede temaer, site FAQ-filer og andre lokale ændringer.
4. Registrer den aktuelle PHP, database, godkendelse og mailkonfiguration.
5. Planlæg et vedligeholdelsesvindue for produktionssystemer.

!!! warning

    Overskriv ikke installationen og antag, at lokale ændringer vil overleve. Sammenlign din konfiguration med den nye prøve, og genanvend bevidste tilsidesættelser.

## Udskift applikationsfiler

Installer en ren kopi af den nye udgivelse. Fremfør stedspecifikke filer, ikke gamle applikationsfiler.

Især:

- start fra den nye `config.inc.php-sample`;
- overfør nødvendige værdier fra den gamle `config.inc.php`;
- genanvend tilpassede temaer og FAQ-indhold bevidst; og
- udskift ikke nye standardfiler med gamle kopier.

## Opgradering af database

MRBS opgraderer understøttede historiske skemaer automatisk, når applikationen først kører. Det kan anmode om databaselegitimationsoplysninger med rettigheder til at ændre tabeller.

Brug en dedikeret opgraderingskonto, hvis den normale runtime-konto ikke kan ændre skemaet.

## Verifikation

Efter opgradering, test:

- login og logout;
- administratoradgang;
- dag-, uge- og månedsvisninger;
- oprette, redigere og slette;
- tilbagevendende reservationer;
- godkendelse og registrering, hvor aktiveret;
- søg, rapporter og eksport;
- e-mail levering; og
- baggrund eller integrationsstier såsom LDAP, SAML eller CMS-login.

Tjek siden administrator **Hjælp** for de forventede MRBS og skemaversioner.

## Rul tilbage

En tilbagerulning kræver både de tidligere programfiler og en kompatibel databasesikkerhedskopiering. Gendannelse af kun filerne kan efterlade det gamle program forbundet til et nyere skema.