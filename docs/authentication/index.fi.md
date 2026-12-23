# Valitse todennusmenetelmä

Todennus vastaa kahteen erilliseen kysymykseen:

1. **Istuntomenetelmä:** miten MRBS vastaanottaa käyttäjän henkilöllisyyden ja säilyttää sen istunnon ajan.
2. **Todennusmenetelmä:** miten MRBS tarkistaa kirjautumistiedot.

Oletusarvot ovat PHP-istunnot ja tietokantatodennus:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Evästeistunnot](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Käyttöoikeustasot

MRBS erottaa toisistaan todentamattomat käyttäjät, todennetut käyttäjät ja järjestelmänvalvojat. Todennus vahvistaa henkilöllisyyden; määritykset tai valittu todennusmenetelmä ratkaisevat käyttöoikeustason.

## Käytettävissä olevat menetelmät kohdassa 1.14.2

| Menetelmä | Käytä milloin |
| --- | --- |
| `db` | MRBS:n halutaan hallitsevan omia käyttäjiään ja salasanojaan |
| `db_ext` | Käyttäjät tallennetaan toiseen SQL-tietokantaan |
| `ldap` | Organisaatiolla on LDAP tai Active Directory |
| `imap`, `imap_php`, `pop3` | Postipalvelin vahvistaa tunnistetiedot |
| `cas` | Organisaatio käyttää CAS-kertakirjautumispalvelua |
| `saml` | SAML-identiteetintarjoaja on käytettävissä SimpleSAMLphp:n kautta |
| `joomla`, `wordpress`, `wix` | MRBS:n halutaan käyttävän sivuston olemassa olevia käyttäjätietoja |
| `config` | Pieni, paikallisesti määritetty käyttäjäluettelo riittää |
| `ext` | Luotettu ulkoinen ohjelma suorittaa vahvistuksen |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Tunnuksia ei vaadita |

Menetelmä `config` ei enää sisällä esimerkkitilejä. Määritä omat käyttäjät tiedoston `config.inc.php` kohdassa `$auth['user']`.

[POP3](external.md#pop3):n USER/PASS-todennus vaatii oletuksena salatun yhteyden.

!!! warning

    Älä valitse todennusmenetelmää vain siksi, että se on helppo ottaa käyttöön. Harkitse salasanan omistajuutta, tilin elinkaarta, kuljetusturvaa, järjestelmänvalvojan kartoittamista ja palautusmenettelyjä.

## Päätöksen opas

- Jos haluat itsenäisen asennuksen, aloita [tietokantatodennuksesta](database.md).
- Käytä [LDAP-todennusta](ldap.md), jos organisaatiolla on hallittu hakemisto.
- Jos käytössä on vakiintunut kertakirjautumisratkaisu, katso [Ulkoiset identiteetintarjoajat](external.md).
- Vältä `config`-menetelmää suurissa tai internetiin avoimissa asennuksissa.
- Käytä `none`-menetelmää vain, jos varaustoimintoja ei tarkoituksellisesti ole rajattu ja muut hallintakeinot suojaavat järjestelmän riittävästi.

## Testaa ennen käyttöönottoa

Tarkista onnistunut ja epäonnistunut sisäänkirjautuminen, uloskirjautuminen, istunnon päättyminen, käytöstä poistetut tilit, järjestelmänvalvojan kartoitus ja käyttäytyminen, kun identiteetin tarjoaja ei ole käytettävissä.

Dokumentoi palautusmenettely, jotta identiteetintarjoajan määritysvirhe ei lukitse kaikkia järjestelmänvalvojia pysyvästi ulos.
