# Välj en autentiseringsmetod

Autentisering omfattar två separata frågor:

1. **Sessionsmetod:** hur MRBS erhåller och kommer ihåg användaridentiteten.
2. **Autentiseringsmetod:** hur MRBS verifierar autentiseringsuppgifter.

Standardinställningarna är PHP sessioner och databasautentisering:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Sessioner med kakor](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Åtkomstnivåer

MRBS skiljer mellan okända användare, autentiserade användare och administratörer. Autentiseringen fastställer identiteten, medan konfigurationen och den valda metoden avgör åtkomstnivån.

## Tillgängliga metoder i 1.14.2

| Metod | Använd när |
| --- | --- |
| `db` | MRBS bör hantera sina egna användare och lösenord |
| `db_ext` | Användare lagras i en annan SQL-databas |
| `ldap` | Organisationen har LDAP eller Active Directory |
| `imap`, `imap_php`, `pop3` | En e-postserver verifierar autentiseringsuppgifter |
| `cas` | Organisationen använder en CAS-tjänst för enkel inloggning |
| `saml` | En SAML identitetsleverantör är tillgänglig via SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS bör använda en befintlig webbplatsidentitet |
| `config` | En liten, lokalt konfigurerad användarlista räcker |
| `ext` | Ett pålitligt externt program utför verifiering |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Ingen behörighetsverifiering krävs |

Metoden `config` innehåller inte längre exempelkonton. Ange egna användare i `$auth['user']` i `config.inc.php`.

[POP3](external.md#pop3) med USER/PASS kräver som standard en krypterad anslutning.

!!! warning

    Välj inte en autentiseringsmetod bara för att den är lätt att aktivera. Tänk på lösenordsägande, kontolivscykel, transportsäkerhet, administratörskartläggning och återställningsprocedurer.

## Beslutsguide

- För en fristående installation, börja med [databasautentisering](database.md).
- För en hanterad organisationskatalog, använd [LDAP](ldap.md).
- För etablerad enkel inloggning, se [externa identitetsleverantörer](external.md).
- Undvik `config` för stora eller internetanslutna installationer.
- Använd `none` endast där bokningsåtgärder är avsiktligt obegränsade och andra kontroller ger en adekvat gräns.

## Testa före utrullning

Verifiera framgångsrik och misslyckad inloggning, utloggning, sessionsutgång, inaktiverade konton, administratörskartläggning och beteende när identitetsleverantören inte är tillgänglig.

Behåll en dokumenterad återställningssökväg så att ett konfigurationsfel från identitetsleverantören inte permanent låser alla administratörer ute.
