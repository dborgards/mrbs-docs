# LDAP todennus

LDAP-todennus varmistaa MRBS-käyttäjät hakemistossa LDAP, kuten OpenLDAP tai Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Laajennus PHP LDAP on asennettava.

## Yhteysasetukset

Määritä hakemistopalvelimet, protokollaversio, siirtosuojaus, perusnimi ja hakusuodattimet kohteessa `config.inc.php`. Kopioi tarvittavat LDAP-asetukset kohdasta `systemdefaults.inc.php` ennen niiden muuttamista.

Suosi salattua siirtoa:

- LDAPS, jos tuettu; tai
- LDAP StartTLS:llä.

Asenna ja tarkista hakemistopalvelimen varmenneketju. Älä poista vahvistusta käytöstä varmenneongelman kiertämiseksi.

## Käyttäjähaku

Kirjautumisnimi löytyy määritetyn käyttäjän määritteen ja suodattimen avulla. Hakemistoasettelut vaihtelevat, joten testaa:

- normaali käyttäjä;
- ylläpitäjä;
- sallitun organisaatioyksikön ulkopuolella oleva käyttäjä;
- käytöstä poistettu tili; ja
- käyttäjänimi, joka sisältää kelvollisia ei-ASCII-merkkejä, jos mahdollista.

## Ryhmät ja ylläpitäjät

MRBS voi käyttää hakemistoattribuutteja ja ryhmäjäsenyyttä käyttäjien tunnistamiseen tai kuvaamiseen. Varmista, että sisäkkäisten ryhmien toiminta vastaa hakemistoasi ja dokumentoi, mitkä ryhmät myöntävät MRBS-hallinnan.

## Attribuuttien kartoitus

Valinnaiset kartoitukset voivat hakea sähköpostiosoitteita ja näyttönimiä:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Attribuuttien nimet ja palautetut muodot vaihtelevat LDAP toteutusten välillä.

## Vianetsintä turvallisesti

LDAP virheenkorjausasetukset voivat paljastaa hakemiston tiedot. Ota ne käyttöön vain rajoitettua testiä varten, rajoita pääsyä ulostuloon ja poista ne käytöstä välittömästi sen jälkeen.

Jos kirjautuminen epäonnistuu, tarkista siirto ja varmenteet ennen hakusuodattimien tai tunnistetietojen vaihtamista.