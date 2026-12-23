# Vælg en autentificeringsmetode

Autentificering besvarer to separate spørgsmål:

1. **Sessionsmetode:** hvordan MRBS opnår og husker brugeridentiteten.
2. **Autentificeringsmetode:** hvordan MRBS kontrollerer legitimationsoplysninger.

Standardindstillingerne er PHP-sessioner og databaseautentificering:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Sessioner med cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Adgangsniveauer

MRBS skelner mellem ikke-loggede brugere, autentificerede brugere og administratorer. Autentificeringen fastslår identiteten; konfigurationen eller den valgte metode bestemmer adgangsniveauet.

## Tilgængelige metoder i 1.14.2

| Metode | Brug hvornår |
| --- | --- |
| `db` | MRBS skal administrere sine egne brugere og adgangskoder |
| `db_ext` | Brugere gemmes i en anden SQL-database |
| `ldap` | Organisationen har LDAP eller Active Directory |
| `imap`, `imap_php`, `pop3` | En mailserver verificerer legitimationsoplysninger |
| `cas` | Organisationen bruger en CAS-single sign-on-tjeneste |
| `saml` | En SAML identitetsudbyder er tilgængelig gennem SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS skal bruge en eksisterende webstedsidentitet |
| `config` | En lille, lokalt konfigureret brugerliste er tilstrækkelig |
| `ext` | Et betroet eksternt program udfører verifikation |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Legitimationsoplysninger kontrolleres ikke |

Metoden `config` indeholder ikke længere eksempelkonti. Angiv dine egne brugere i `$auth['user']` i `config.inc.php`.

[POP3](external.md#pop3) med USER/PASS kræver som standard en krypteret forbindelse.

!!! warning

    Vælg ikke en autentificeringsmetode, blot fordi den er nem at aktivere. Overvej ejerskab af adgangskoder, kontienes livscyklus, transportsikkerhed, administratortilknytning og gendannelsesprocedurer.

## Beslutningsvejledning

- For en selvstændig installation skal du begynde med [databaseautentificering](database.md).
- Brug [LDAP](ldap.md) til en administreret organisationsmappe.
- For etableret single sign-on, se [eksterne identitetsudbydere](external.md).
- Undgå `config` for større eller internetvendte installationer.
- Brug kun `none`, hvor reservationshandlinger er bevidst ubegrænsede, og andre kontroller giver en passende grænse.

## Test før udrulning

Kontrollér vellykket og mislykket login, logout, sessionsudløb, deaktiverede konti, administratortilknytning og adfærden, når identitetsudbyderen ikke er tilgængelig.

Opbevar en dokumenteret gendannelsessti, så en identitetsudbyderkonfigurationsfejl ikke permanent låser alle administratorer ude.
