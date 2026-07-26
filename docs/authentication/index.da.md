# Vælg en godkendelsesmetode

Godkendelse besvarer to separate spørgsmål:

1. **Sessionsmetode:** hvordan MRBS opnår og husker brugeridentiteten.
2. **Godkendelsesmetode:** hvordan MRBS verificerer legitimationsoplysninger.

Standardindstillingerne er PHP sessioner og databasegodkendelse:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

## Adgangsniveauer

MRBS genkender ukendte brugere, godkendte brugere og administratorer. Autentificering etablerer identitet; konfiguration eller den valgte backend bestemmer adgangsniveauet.

## Tilgængelige metoder i 1.12.2

| Metode | Brug hvornår |
| --- | --- |
| `db` | MRBS skal administrere sine egne brugere og adgangskoder |
| `db_ext` | Brugere gemmes i en anden SQL-database |
| `ldap` | Organisationen har LDAP eller Active Directory |
| `imap`, `imap_php`, `pop3`, `smtp` | En mailserver verificerer legitimationsoplysninger |
| `cas` | Organisationen bruger en CAS-single sign-on-tjeneste |
| `saml` | En SAML identitetsudbyder er tilgængelig gennem SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS skal bruge en eksisterende webstedsidentitet |
| `config` | En lille, lokalt konfigureret brugerliste er tilstrækkelig |
| `ext` | Et betroet eksternt program udfører verifikation |
| `none` | Der kræves ingen legitimationsbekræftelse |

!!! warning

    Vælg ikke en godkendelsesmetode, kun fordi den er nem at aktivere. Overvej adgangskodeejerskab, kontolivscyklus, transportsikkerhed, administratorkortlægning og gendannelsesprocedurer.

## Beslutningsvejledning

- For en selvstændig installation, start med [databasegodkendelse](database.md).
- Brug [LDAP](ldap.md) til en administreret organisationsmappe.
- For etableret single sign-on, se [eksterne identitetsudbydere](external.md).
- Undgå `config` for større eller internetvendte installationer.
- Brug kun `none`, hvor reservationshandlinger er bevidst ubegrænsede, og andre kontroller giver en passende grænse.

## Test før udrulning

Bekræft succesfuldt og mislykket login, logout, sessionsudløb, deaktiverede konti, administratorkortlægning og adfærd, når identitetsudbyderen ikke er tilgængelig.

Opbevar en dokumenteret gendannelsessti, så en identitetsudbyderkonfigurationsfejl ikke permanent låser alle administratorer ude.