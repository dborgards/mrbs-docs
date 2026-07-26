# Valitse todennusmenetelmä

Todennus vastaa kahteen erilliseen kysymykseen:

1. **Istuntomenetelmä:** kuinka MRBS hankkii ja muistaa käyttäjän identiteetin.
2. **Todennusmenetelmä:** kuinka MRBS vahvistaa kirjautumistiedot.

Oletusarvot ovat PHP istunnot ja tietokannan todennus:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

## Käyttöoikeustasot

MRBS tunnistaa tuntemattomat käyttäjät, todennetut käyttäjät ja järjestelmänvalvojat. Todennus vahvistaa henkilöllisyyden; kokoonpano tai valittu taustaohjelma määrittää käyttöoikeustason.

## Käytettävissä olevat menetelmät kohdassa 1.12.2

| Menetelmä | Käytä milloin |
| --- | --- |
| `db` | MRBS pitäisi hallita omia käyttäjiään ja salasanojaan |
| `db_ext` | Käyttäjät tallennetaan toiseen SQL-tietokantaan |
| `ldap` | Organisaatiolla on LDAP tai Active Directory |
| `imap`, `imap_php`, `pop3`, `smtp` | Postipalvelin vahvistaa tunnistetiedot |
| `cas` | Organisaatio käyttää CAS-kertakirjautumispalvelua |
| `saml` | Tunnistetietojen toimittaja SAML on saatavilla SimpleSAMLphp:n kautta |
| `joomla`, `wordpress`, `wix` | MRBS tulisi käyttää olemassa olevaa sivustoidentiteettiä |
| `config` | Pieni, paikallisesti määritetty käyttäjäluettelo riittää |
| `ext` | Luotettu ulkoinen ohjelma suorittaa vahvistuksen |
| `none` | Tunnuksia ei vaadita |

!!! warning

    Älä valitse todennusmenetelmää vain siksi, että se on helppo ottaa käyttöön. Harkitse salasanan omistajuutta, tilin elinkaarta, kuljetusturvaa, järjestelmänvalvojan kartoittamista ja palautusmenettelyjä.

## Päätöksen opas

- Jos haluat asentaa itsenäisesti, aloita numerolla [tietokannan todennus](database.md).
- Käytä hallitun organisaation hakemistoa [LDAP](ldap.md).
- Katso vakiintunut kertakirjautuminen osoitteesta [ulkoiset identiteetin tarjoajat](external.md).
- Vältä numeroa `config` suurissa tai Internetiin päin olevissa asennuksissa.
- Käytä numeroa `none` vain silloin, kun varaustoimintoja ei ole tarkoituksella rajoitettu ja muut säätimet tarjoavat riittävän rajan.

## Testaa ennen käyttöönottoa

Tarkista onnistunut ja epäonnistunut sisäänkirjautuminen, uloskirjautuminen, istunnon päättyminen, käytöstä poistetut tilit, järjestelmänvalvojan kartoitus ja käyttäytyminen, kun identiteetin tarjoaja ei ole käytettävissä.

Säilytä dokumentoitu palautuspolku, jotta identiteetintarjoajan määritysvirhe ei lukitse jokaista järjestelmänvalvojaa pysyvästi ulos.