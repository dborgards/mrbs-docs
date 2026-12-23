# Velg en autentiseringsmetode

Autentisering svarer på to separate spørsmål:

1. **Søktmetode:** hvordan MRBS skaffer og husker brukeridentiteten.
2. **Autentiseringsmetode:** hvordan MRBS bekrefter legitimasjon.

Standardinnstillingene er PHP økter og databaseautentisering:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Økter med informasjonskapsler](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Tilgangsnivåer

MRBS gjenkjenner ukjente brukere, autentiserte brukere og administratorer. Autentisering etablerer identitet; konfigurasjonen eller den valgte autentiseringsmetoden bestemmer tilgangsnivået.

## Tilgjengelige metoder i 1.14.2

| Metode | Bruk når |
| --- | --- |
| `db` | MRBS bør administrere sine egne brukere og passord |
| `db_ext` | Brukere lagres i en annen SQL-database |
| `ldap` | Organisasjonen har LDAP eller Active Directory |
| `imap`, `imap_php`, `pop3` | En e-postserver bekrefter legitimasjonen |
| `cas` | Organisasjonen bruker en CAS single sign-on-tjeneste |
| `saml` | En SAML identitetsleverandør er tilgjengelig gjennom SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS bør bruke en eksisterende nettstedsidentitet |
| `config` | En liten, lokalt konfigurert brukerliste er tilstrekkelig |
| `ext` | Et pålitelig eksternt program utfører verifisering |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Ingen legitimasjonsbekreftelse er nødvendig |

Metoden `config` har ikke lenger eksempelkontoer. Legg inn egne brukere i `$auth['user']` i `config.inc.php`.

[POP3](external.md#pop3) med USER/PASS krever som standard en kryptert tilkobling.

!!! warning

    Ikke velg en autentiseringsmetode bare fordi den er enkel å aktivere. Vurder passordeierskap, kontolivssyklus, transportsikkerhet, administratorkartlegging og gjenopprettingsprosedyrer.

## Beslutningsguide

- For en frittstående installasjon, start med [databaseautentisering](database.md).
- For en administrert organisasjonskatalog, bruk [LDAP](ldap.md).
- For etablert enkeltpålogging, se [eksterne identitetsleverandører](external.md).
- Unngå `config` for store eller internettvendte installasjoner.
- Bruk `none` bare der bestillingshandlinger er med vilje ubegrensede og andre kontroller gir en tilstrekkelig grense.

## Test før utrulling

Bekreft vellykket og mislykket pålogging, utlogging, øktutløp, deaktiverte kontoer, administratorkartlegging og atferd når identitetsleverandøren er utilgjengelig.

Behold en dokumentert gjenopprettingsbane slik at en konfigurasjonsfeil fra identitetsleverandøren ikke låser hver administrator permanent ute.