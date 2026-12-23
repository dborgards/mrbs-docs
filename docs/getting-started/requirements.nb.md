# Krav

MRBS 1.14.2 er en PHP-applikasjon støttet av MySQL, MariaDB eller PostgreSQL. Klargjør applikasjonsserveren og databasen før du installerer filene.

## Støttet plattform

| Komponent | Minimum | Anbefalt |
| --- | --- | --- |
| PHP | 7.2.5 | En for øyeblikket støttet PHP-utgivelse |
| MySQL | 5.5.3 | 5.7.5 eller senere |
| MariaDB | Kompatibel MySQL utgivelse | 10.0.2 eller senere |
| PostgreSQL | 8.2 | En for øyeblikket støttet PostgreSQL-utgivelse |
| Nettleser | Moderne nettleser | JavaScript aktivert |

MRBS kan kjøres under hvilken som helst webserver som støttes av PHP. Apache, nginx med PHP-FPM og IIS er vanlige valg.

!!! note "Versjonsomfang"

    Dette er kravene publisert med MRBS 1.14.2. Operativsystemet og databaseleverandøren kan påtvinge nyere støttede versjoner.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## PHP utvidelser

Installer utvidelsen for databasen du har tenkt å bruke, sammen med de nødvendige og anbefalte utvidelsene nedenfor.

| Forlengelse | Status | Formål |
| --- | --- | --- |
| `iconv` | Obligatorisk | Tegnsett konvertering og internasjonalisering |
| `pdo_mysql` | Påkrevd for MySQL/MariaDB | Databasetilkobling |
| `pdo_pgsql` | Påkrevd for PostgreSQL | Databasetilkobling |
| `intl` | Anbefalt | Lokalitetsbevisst formatering og sortering |
| `mbstring` | Anbefalt | Flerbyte strenghåndtering |

Andre funksjoner kan kreve ytterligere utvidelser. LDAP-autentiseringsbehov `ldap`; IMAP-autentisering trenger `imap`; og noen integrasjoner har sine egne krav.

Sjekk den aktive kommandolinjen PHP installasjonen med:

```console
php --version
php --modules
```

Nettserveren kan bruke en annen PHP-installasjon. Etter oppsett kan en administrator åpne **Help** i MRBS for å se PHP-versjonen og innlastede utvidelser som brukes av nettapplikasjonen.

## Databasetilgang

Opprett:

- en tom database for MRBS;
- en databasekonto MRBS kan bruke under kjøring; og
- legitimasjon med rettigheter for skjemaendrende for installasjon og oppgraderinger.

Oppgraderingskontoen kan være atskilt fra den lavere privilegerte applikasjonskontoen. Sikkerhetskopier alltid databasen før en oppgradering.

## Før du fortsetter

Du bør vite:

- tidssonen til rommene som bestilles;
- om du vil bruke MySQL/MariaDB eller PostgreSQL;
- databaseverten, navn, brukernavn og passord;
- den offentlige nettadressen som MRBS vil bli servert på; og
- som [autentiseringsmetode](../authentication/index.md) du har tenkt å bruke.

Fortsett med [Installasjon](installation.md).
