# Krav

MRBS 1.13.3 er en PHP-applikation, der understøtter MySQL, MariaDB og PostgreSQL. Forbered webserveren og databasen, før du installerer filerne.

## Understøttet platform

| Komponent | Minimum | Anbefales |
| --- | --- | --- |
| PHP | 7.2.5 | En aktuelt understøttet PHP-udgivelse |
| MySQL | 5.5.3 | 5.7.5 eller senere |
| MariaDB | MySQL-kompatibel udgivelse | 10.0.2 eller senere |
| PostgreSQL | 8.2 | En aktuelt understøttet PostgreSQL-udgivelse |
| Browser | Moderne browser | JavaScript aktiveret |

MRBS kan køre under enhver webserver, der understøttes af PHP. Apache, nginx med PHP-FPM og IIS er almindelige valg.

!!! note "Versionsomfang"

    Dette er kravene, der blev offentliggjort sammen med MRBS 1.13.3. Dit operativsystem eller din databaseleverandør kan kræve nyere understøttede versioner.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/AUTHENTICATION.md)

## PHP-udvidelser

Installer udvidelsen til den database, du har til hensigt at bruge, sammen med de nødvendige og anbefalede udvidelser nedenfor.

| Udvidelse | Status | Formål |
| --- | --- | --- |
| `iconv` | Påkrævet | Tegnsætkonvertering og internationalisering |
| `pdo_mysql` | Påkrævet til MySQL/MariaDB | Databaseforbindelse |
| `pdo_pgsql` | Påkrævet til PostgreSQL | Databaseforbindelse |
| `intl` | Anbefales | Landestilpasset formatering og sortering |
| `mbstring` | Anbefales | Håndtering af multibyte strenge |

Andre funktioner kan kræve yderligere udvidelser. LDAP-autentificering kræver `ldap`, IMAP-autentificering kræver `imap`, og nogle integrationer har deres egne krav.

Kontrollér den aktive PHP-installation til kommandolinjen med:

```console
php --version
php --modules
```

Webserveren kan bruge en anden PHP-installation. Efter opsætningen kan en administrator åbne **Hjælp** i MRBS for at se den PHP-version og de indlæste udvidelser, som webapplikationen bruger.

## Databaseadgang

Opret:

- en tom database for MRBS;
- en databasekonto, som MRBS kan bruge under drift;
- legitimationsoplysninger med skemaændringsrettigheder til installation og opgraderinger.

Kontoen til opgraderinger kan være adskilt fra den driftskonto, der har færre rettigheder. Sikkerhedskopiér altid databasen før en opgradering.

## Inden du fortsætter

Du bør vide:

- tidszonen for de lokaler, der bookes;
- om du vil bruge MySQL/MariaDB eller PostgreSQL;
- databaseværten, databasenavnet, brugernavnet og adgangskoden;
- den offentlige URL, hvor MRBS vil blive vist; og
- hvilken [autentificeringsmetode](../authentication/index.md) du vil bruge.

Fortsæt med [Installation](installation.md).
