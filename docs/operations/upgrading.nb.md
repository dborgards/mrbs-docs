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

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 versjonsnotater](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Økter med informasjonskapsler](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Hvis `$auth['session_cookie']['secret']` mangler, er tom eller fortsatt har den gamle standardverdien, lager MRBS en tilfeldig signeringsnøkkel og lagrer den i databasen. Brukerne må logge inn på nytt.
- `$auth['session_cookie']['include_ip']` virker nå. Med standardverdien `true` krever endret IP-adresse ny innlogging. Velg bare `false` hvis hyppige adresseendringer hindrer tilgang.

## 1.14.0 → 1.14.1 {#calendar-url}

**Importer en kalender via URL**

Bruk den endelige HTTP- eller HTTPS-adressen. Vertsnavnet må bare peke på offentlige IP-adresser, og nettserveren må kunne kontakte verten direkte. MRBS følger ikke omdirigeringer.

Last ned kalendere fra intranettet eller en privat adresse og importer dem som filer.

## 1.13.x → 1.14.0

- Fjern gamle kopier av `checklang.php` fra webkatalogen. Kjør [`check_language.php`](../admin-guide/text-and-translations.md) på en testkopi. Bare administratorer som står i `$auth['check_language_users']`, har tilgang.
- Metoden [`config`](../authentication/index.md) har ikke lenger eksempelkontoer. Legg inn egne brukere i `$auth['user']` i `config.inc.php`.
- [LDAP](../authentication/ldap.md)-pålogging med passord krever som standard LDAPS eller StartTLS. Hvis StartTLS mislykkes, avvises tilkoblingen alltid.
- [POP3](../authentication/external.md#pop3) med USER/PASS krever som standard en kryptert tilkobling.
- [SMTP](../admin-guide/email.md) med autentisering krever som standard TLS. Hvis `$smtp_settings['secure']` er tom, brukes STARTTLS.

!!! warning

    La disse unntakene være deaktivert. Ellers kan passord bli synlige på nettverket.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Med `db` krever tilbakestilling av passord en fullstendig offentlig URL i `$url_base` med protokoll, vert og sti. Ellers skjules lenken og forespørsler sendes tilbake til innlogging.

```php
$url_base = "https://example.org/mrbs";
```

- Bruk en tabell for argumenter med mellomrom i `ext` og `nw`. Strenger deles ved blanktegn, også innenfor anførselstegn.
- CSV-eksport setter en apostrof foran tekst som begynner med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tall endres ikke.
- Fjern `$clipped`. Månedsvisningen bruker fortsatt `$clipped_month`.

[Eksternt program](../authentication/external.md) · [Søk og rapporter](../user-guide/search-and-reports.md)

## Erstatt applikasjonsfiler

Installer innholdet i `web/` i en ny mappe. Hvis du overskriver den gamle, kan utdaterte filer bli liggende.

Spesielt:

- start fra den nye `config.inc.php-sample`;
- overføre nødvendige verdier fra den gamle `config.inc.php`;
- bruke tilpassede temaer og FAQ-innhold på nytt bevisst; og
- ikke erstatt nye standardfiler med gamle kopier.

## Database oppgradering

Standardskjemaet har fortsatt versjon 82. Ikke kjør installasjonsskriptene på nytt.

MRBS oppgraderer støttede historiske skjemaer automatisk når applikasjonen først kjøres. Den kan be om databaselegitimasjon med rettigheter til å endre tabeller.

Bruk en dedikert oppgraderingskonto hvis den vanlige applikasjonskontoen ikke kan endre skjemaet.

## Bekreftelse

Sjekk vert og sti i tilbakestillingslenken i e-posten. Bestill samme rom og tidspunkt samtidig i to økter. Bare én bestilling skal lykkes.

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