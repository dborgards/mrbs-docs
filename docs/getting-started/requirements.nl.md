# Vereisten

MRBS 1.14.0 is een PHP-applicatie ondersteund door MySQL, MariaDB of PostgreSQL. Bereid de applicatieserver en database voor voordat u de bestanden installeert.

## Ondersteund platform

| Onderdeel | Minimaal | Aanbevolen |
| --- | --- | --- |
| PHP | 7.2.5 | Een momenteel ondersteunde release PHP |
| MySQL | 5.5.3 | 5.7.5 of hoger |
| MariaDB | Compatibele versie MySQL | 10.0.2 of hoger |
| PostgreSQL | 8.2 | Een momenteel ondersteunde release PostgreSQL |
| Browser | Moderne browser | JavaScript ingeschakeld |

MRBS kan draaien op elke webserver die wordt ondersteund door PHP. Apache, nginx met PHP-FPM en IIS zijn veel voorkomende keuzes.

!!! note "Versiebereik"

    Dit zijn de vereisten gepubliceerd met MRBS 1.14.0. Uw besturingssysteem en databaseleverancier kunnen nieuwere ondersteunde versies opleggen.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md)

## PHP extensies

Installeer de extensie voor de database die u wilt gebruiken, samen met de vereiste en aanbevolen extensies hieronder.

| Verlenging | Status | Doel |
| --- | --- | --- |
| `iconv` | Vereist | Karaktersetconversie en internationalisering |
| `pdo_mysql` | Vereist voor MySQL/MariaDB | Databaseverbinding |
| `pdo_pgsql` | Vereist voor PostgreSQL | Databaseverbinding |
| `intl` | Aanbevolen | Lokaalbewuste opmaak en sortering |
| `mbstring` | Aanbevolen | Multibyte-stringverwerking |

Voor andere functies kunnen aanvullende uitbreidingen nodig zijn. LDAP-authenticatiebehoeften `ldap`; IMAP-authenticatie vereist `imap`; en sommige integraties hebben hun eigen vereisten.

Controleer de actieve opdrachtregel-installatie PHP met:

```console
php --version
php --modules
```

De webserver gebruikt mogelijk een andere PHP installatie. Na de installatie kan een beheerder **Help** openen in MRBS om de versie PHP en de geladen extensies te bekijken die door de webapplicatie worden gebruikt.

## Databasetoegang

Creëer:

- een lege database voor MRBS;
- een databaseaccount dat de MRBS-toepassing kan gebruiken; en
- inloggegevens met rechten voor het wijzigen van het schema voor installatie en upgrades.

Het upgradeaccount kan gescheiden zijn van het toepassingsaccount met lagere bevoegdheden. Maak altijd een back-up van de database voordat u een upgrade uitvoert.

## Voordat u verdergaat

Je moet weten:

- de tijdzone van de geboekte ruimtes;
- of u MySQL/MariaDB of PostgreSQL gaat gebruiken;
- de databasehost, naam, gebruikersnaam en wachtwoord;
- de openbare URL waarop MRBS wordt aangeboden; en
- welke [authenticatiemethode](../authentication/index.md) u wilt gebruiken.

Ga verder met [Installatie](installation.md).
