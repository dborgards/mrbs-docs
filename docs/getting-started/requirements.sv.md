# Krav

MRBS 1.14.2 är ett PHP-program som använder MySQL, MariaDB eller PostgreSQL. Förbered webbservern och databasen före installationen.

## Plattform som stöds

| Komponent | Minimum | Rekommenderas |
| --- | --- | --- |
| PHP | 7.2.5 | En för närvarande stödd version av PHP |
| MySQL | 5.5.3 | 5.7.5 eller senare |
| MariaDB | Kompatibel MySQL release | 10.0.2 eller senare |
| PostgreSQL | 8.2 | En för närvarande stödd version PostgreSQL |
| Webbläsare | Modern webbläsare | JavaScript aktiverat |

MRBS kan köras under vilken webbserver som helst som stöds av PHP. Apache, nginx med PHP-FPM och IIS är vanliga val.

!!! note "Versionsomfång"

    Dessa är kraven publicerade med MRBS 1.14.2. Ditt operativsystem och databasleverantör kan införa nyare versioner som stöds.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## PHP-tillägg

Installera tillägget för databasen du tänker använda, tillsammans med de nödvändiga och rekommenderade tilläggen nedan.

| Förlängning | Status | Syfte |
| --- | --- | --- |
| `iconv` | Krävs | Karaktärsuppsättning omvandling och internationalisering |
| `pdo_mysql` | Krävs för MySQL/MariaDB | Databasanslutning |
| `pdo_pgsql` | Krävs för PostgreSQL | Databasanslutning |
| `intl` | Rekommenderas | Platsmedveten formatering och sortering |
| `mbstring` | Rekommenderas | Flerbyte stränghantering |

Andra funktioner kan kräva ytterligare tillägg. LDAP-autentisering kräver `ldap`, IMAP-autentisering kräver `imap`, och vissa integrationer har egna krav.

Kontrollera den aktiva kommandoraden PHP installationen med:

```console
php --version
php --modules
```

Webbservern kan använda en annan PHP installation. Efter installationen kan en administratör öppna **Help** i MRBS för att se PHP-versionen och laddade tillägg som används av webbapplikationen.

## Databasåtkomst

Skapa:

- en tom databas för MRBS;
- ett databaskonto MRBS kan användas vid körning; och
- autentiseringsuppgifter med schemaändringsrättigheter för installation och uppgraderingar.

Uppgraderingskontot kan vara separat från programmets mindre privilegierade databaskonto. Säkerhetskopiera alltid databasen före en uppgradering.

## Innan du fortsätter

Du bör veta:

- tidszonen för de rum som bokas;
- om du kommer att använda MySQL/MariaDB eller PostgreSQL;
- databasvärden, namn, användarnamn och lösenord;
- den offentliga webbadressen där MRBS kommer att visas; och
- vilken [autentiseringsmetod](../authentication/index.md) du tänker använda.

Fortsätt med [Installation](installation.md).
