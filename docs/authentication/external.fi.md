# Ulkoiset identiteetin tarjoajat

MRBS 1.12.2 voidaan integroida useisiin olemassa oleviin identiteettijärjestelmiin. Valitse organisaatiosi jo käyttämä ja tukema menetelmä.

## CAS

Määritä CAS-isäntä, portti ja konteksti ja anna luotettava CA-varmennepolku.

```php
$auth["type"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Pidä palvelimen validointi käytössä tuotannossa.

## SAML

SAML -tuki käyttää olemassa olevaa SimpleSAMLphp-asennusta. Määritä sen absoluuttinen polku, todennuslähde ja attribuuttien kartoitus:

```php
$auth["type"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Yhdistä muuttumaton, yksilöllinen identiteetti käyttäjätunnukseen MRBS. Testaa attribuutin puuttuminen ja muutokset sekä onnistunut polku.

## WordPress ja Joomla

Nämä menetelmät lataavat ympäröivän sisällönhallintajärjestelmän ja käyttävät uudelleen sen tilejä ja rooleja. Määritä suhteellinen asennuspolku ja määritä käyttäjän ja järjestelmänvalvojan roolit erikseen.

CMS:n päivitykset voivat vaikuttaa integrointikäyttäytymiseen. Testaa MRBS kirjautumista jokaisen CMS-päivityksen jälkeen.

## Wix

Wix-integraatio käyttää sivuston API-avainta ja merkkiä tai profiilitietoja. Pidä API-tunnistetiedot poissa arkistosta ja käytä kapeimpia saatavilla olevia käyttöoikeuksia.

## Ulkoinen tietokanta

`db_ext` lukee käyttäjiä erillisestä SQL-tietokannasta. Määritä erillinen vain luku -tietokantatili, jos mahdollista, ja valitse oikea salasanamuoto.

## Ulkoinen ohjelma

Menetelmä `ext` siirtää todennustyön määritettyyn suoritettavaan tiedostoon. Käsittele ohjelmaa ja jokaista argumenttia turvallisuuden kannalta arkaluontoisina. Vältä shellin interpolointia, rajoita tiedostojärjestelmän käyttöoikeuksia äläkä koskaan kirjaa salasanoja.

## Käyttöönoton tarkistuslista

- Vahvista henkilöllisyyden tarjoaja TLS.
- Kartan ylläpitäjät nimenomaisesti.
- Testaa uloskirjautumista ja istunnon päättymistä.
- Testaa käytöstä ja poistettuja käyttäjiä.
- Määritä käyttäytyminen palveluntarjoajan seisokkien aikana.
- Säilytä palautusmenettely määritysvirheiden varalta.