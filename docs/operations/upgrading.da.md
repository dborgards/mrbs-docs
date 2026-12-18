# Opgradering

Planlæg en MRBS-opgradering som en applikations- og databaseændring.

## Før opgraderingen

1. Læs udgivelsesbemærkningerne for hver version, der krydses.
2. Sikkerhedskopier databasen og kontroller, at den kan gendannes.
3. Sikkerhedskopiér `config.inc.php`, brugerdefinerede temaer, lokale FAQ-filer og andre lokale ændringer.
4. Notér den aktuelle konfiguration af PHP, database, autentificering og mail.
5. Planlæg et vedligeholdelsesvindue for produktionssystemer.

!!! warning

    Overskriv ikke installationen i forventning om, at lokale ændringer bevares. Sammenlign konfigurationen med den nye eksempelkonfiguration, og overfør de tilsigtede ændringer igen.

## 1.12.x → 1.13.3

[Udgivelsesnoter til MRBS 1.13.3](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

Ved `db` kræver nulstilling af adgangskoder en fuld offentlig URL i `$url_base` med protokol, vært og sti. Ellers skjules linket, og anmodninger sendes tilbage til login.

```php
$url_base = "https://example.org/mrbs";
```

- Brug et array til argumenter med mellemrum i `ext` og `nw`. Strenge opdeles ved blanktegn, også inden for anførselstegn.
- CSV-eksport sætter en apostrof foran tekst, der starter med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tal ændres ikke.
- Fjern `$clipped`. Månedsvisningen bruger stadig `$clipped_month`.

[Eksternt program](../authentication/external.md) · [Søgning og rapporter](../user-guide/search-and-reports.md)

## Udskift applikationsfiler

Installer en ren kopi af den nye udgivelse. Overfør filer, der tilhører installationen, men ikke gamle applikationsfiler.

Især:

- start fra den nye `config.inc.php-sample`;
- overfør nødvendige værdier fra den gamle `config.inc.php`;
- genanvend tilpassede temaer og FAQ-indhold bevidst; og
- udskift ikke nye standardfiler med gamle kopier.

## Opgradering af database

Standardskemaet forbliver på version 82. Kør ikke installationsscripts igen.

MRBS opgraderer automatisk understøttede ældre skemaer, første gang applikationen køres. Det kan kræve en databasekonto med ret til at ændre tabeller.

Brug en dedikeret opgraderingskonto, hvis applikationens normale databasekonto ikke kan ændre skemaet.

## Verifikation

Kontrollér vært og sti i nulstillingsmailen. Book samme lokale og tidspunkt samtidig i to sessioner. Kun én booking må lykkes.

Test efter opgraderingen:

- login og logout;
- administratoradgang;
- dag-, uge- og månedsvisninger;
- oprettelse, redigering og sletning af bookinger;
- tilbagevendende reservationer;
- godkendelse og registrering, hvor aktiveret;
- søgning, rapporter og eksport;
- levering af e-mail;
- understøttende tjenester og integrationer som LDAP, SAML eller CMS-login.

Kontrollér som administrator på siden **Hjælp**, at de forventede versioner af MRBS og databaseskemaet vises.

## Rul tilbage

En tilbagerulning kræver både de tidligere programfiler og en kompatibel databasesikkerhedskopiering. Gendannelse af kun filerne kan efterlade det gamle program forbundet til et nyere skema.
