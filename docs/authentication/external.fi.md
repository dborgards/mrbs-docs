# Ulkoiset identiteetintarjoajat

MRBS 1.14.0 voidaan integroida useisiin olemassa oleviin identiteettijärjestelmiin. Valitse organisaatiosi jo käyttämä ja tukema menetelmä.

## CAS

Määritä CAS-isäntä, portti ja konteksti ja anna luotettava CA-varmennepolku.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Pidä palvelimen validointi käytössä tuotannossa.

## SAML

SAML-tuki käyttää olemassa olevaa SimpleSAMLphp-asennusta. Määritä sen absoluuttinen polku, todennuslähde ja attribuuttien vastaavuudet:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Yhdistä muuttumaton yksilöllinen tunniste MRBS-käyttäjätunnukseen. Testaa onnistuneen kirjautumisen lisäksi myös puuttuva ja muuttunut attribuutti.

## WordPress ja Joomla

Nämä menetelmät lataavat ympäröivän sisällönhallintajärjestelmän ja käyttävät uudelleen sen tilejä ja rooleja. Määritä suhteellinen asennuspolku ja määritä käyttäjän ja järjestelmänvalvojan roolit erikseen.

Sisällönhallintajärjestelmän päivitykset voivat vaikuttaa integraation toimintaan. Testaa MRBS-kirjautuminen jokaisen päivityksen jälkeen.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

Wix-integraatio käyttää sivuston API-avainta sekä käyttöoikeustunnusta tai profiilitietoja. Älä tallenna API-tunnistetietoja lähdekoodivarastoon, ja myönnä niille vain välttämättömät käyttöoikeudet.

## Ulkoinen tietokanta

`db_ext` lukee käyttäjät erillisestä SQL-tietokannasta. Käytä mahdollisuuksien mukaan erillistä tietokantatiliä, jolla on vain lukuoikeus, ja valitse oikea salasanamuoto.

## Ulkoinen ohjelma

Menetelmä `ext` siirtää todennustyön määritettyyn suoritettavaan tiedostoon. Käsittele ohjelmaa ja jokaista argumenttia turvallisuuden kannalta arkaluontoisina. Vältä shellin interpolointia, rajoita tiedostojärjestelmän käyttöoikeuksia äläkä koskaan kirjaa salasanoja.

Anna välilyöntejä sisältävät argumentit taulukkona menetelmissä `ext` ja `nw`. Merkkijonot jaetaan tyhjemerkkien kohdalta myös lainausmerkkien sisällä.

**`ext`**

```php
$auth['type'] = 'ext';
$auth['prog'] = '/usr/local/bin/check-user';
$auth['params'] = ['/etc/room service/users', '#USERNAME#', '#PASSWORD#'];
```

**`nw`** · `-S … -U username` · STDIN (`password`)

```php
$auth['type'] = 'nw';
$auth['prog'] = '/usr/local/bin/check-netware';
$auth['params'] = ['Server A'];
```

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md)

## POP3

POP3:n USER/PASS-todennus vaatii oletuksena salatun yhteyden.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Käyttöönoton tarkistuslista

- Vahvista identiteetintarjoajan TLS-yhteys.
- Määritä järjestelmänvalvojat nimenomaisesti.
- Testaa uloskirjautumista ja istunnon päättymistä.
- Testaa käytöstä poistetut ja poistetut käyttäjät.
- Määritä käyttäytyminen palveluntarjoajan seisokkien aikana.
- Säilytä palautusmenettely määritysvirheiden varalta.
