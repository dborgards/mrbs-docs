# Krav

MRBS 1.12.2 er en PHP-applikation understøttet af MySQL, MariaDB eller PostgreSQL. Forbered applikationsserveren og databasen, før du installerer filerne.

## Understøttet platform

| Komponent | Minimum | Anbefales |
| --- | --- | --- |
| PHP | 7.2.5 | En aktuelt understøttet PHP-udgivelse |
| MySQL | 5.5.3 | 5.7.5 eller senere |
| MariaDB | Kompatibel MySQL udgivelse | 10.0.2 eller senere |
| PostgreSQL | 8.2 | En aktuelt understøttet PostgreSQL-udgivelse |
| Browser | Moderne browser | JavaScript aktiveret |

MRBS kan køre under enhver webserver, der understøttes af PHP. Apache, nginx med PHP-FPM og IIS er almindelige valg.

!!! note "Versionsomfang"

    Dette er kravene offentliggjort med MRBS 1.12.2. Dit operativsystem og databaseleverandør kan påtvinge nyere understøttede versioner.

## PHP udvidelser

Installer udvidelsen til den database, du har til hensigt at bruge, sammen med de nødvendige og anbefalede udvidelser nedenfor.

| Forlængelse | Status | Formål |
| --- | --- | --- |
| `iconv` | Påkrævet | Karaktersæt konvertering og internationalisering |
| `pdo_mysql` | Påkrævet til MySQL/MariaDB | Databaseforbindelse |
| `pdo_pgsql` | Påkrævet til PostgreSQL | Databaseforbindelse |
| `intl` | Anbefales | Lokalitetsbevidst formatering og sortering |
| `mbstring` | Anbefales | Håndtering af multibyte strenge |

Andre funktioner kan kræve yderligere udvidelser. LDAP godkendelsesbehov `ldap`; IMAP-godkendelse kræver `imap`; og nogle integrationer har deres egne krav.

Tjek den aktive kommandolinje PHP installation med:

```console
php --version
php --modules
```

Webserveren kan bruge en anden PHP installation. Efter opsætningen kan en administrator åbne **Hjælp** i MRBS for at se PHP-versionen og indlæste udvidelser, der bruges af webapplikationen.

## Database adgang

Opret:

- en tom database for MRBS;
- en databasekonto MRBS kan bruge under kørsel; og
- legitimationsoplysninger med skemaændringsrettigheder til installation og opgraderinger.

Opgraderingskontoen kan være adskilt fra den lavere privilegerede runtime-konto. Sikkerhedskopier altid databasen før en opgradering.

## Inden du fortsætter

Du bør vide:

- tidszonen for de værelser, der reserveres;
- om du vil bruge MySQL/MariaDB eller PostgreSQL;
- databaseværten, navn, brugernavn og adgangskode;
- den offentlige URL, hvor MRBS vil blive vist; og
- hvilken [autentificeringsmetode](../authentication/index.md) du har tænkt dig at bruge.

Fortsæt med [Installation](installation.md).
