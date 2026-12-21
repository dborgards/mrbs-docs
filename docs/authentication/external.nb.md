# Eksterne identitetsleverandører

MRBS 1.14.0 kan integreres med flere eksisterende identitetssystemer. Velg helst metoden organisasjonen allerede bruker og støtter.

## CAS

Konfigurer CAS-verten, porten og konteksten, og oppgi en klarert CA-sertifikatbane.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Hold servervalidering aktivert i produksjonen.

## SAML

SAML-støtte bruker en eksisterende SimpleSAMLphp-installasjon. Konfigurer dens absolutte bane, autentiseringskilden og attributtilordning:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Tilordne en uforanderlig, unik identitet til MRBS brukernavnet. Test attributtfravær og endringer samt den vellykkede banen.

## WordPress og Joomla

Disse metodene laster det omkringliggende CMS og gjenbruker dets kontoer og roller. Konfigurer den relative installasjonsbanen og tilordne bruker- og administratorroller eksplisitt.

Oppgraderinger til CMS kan påvirke integrasjonsatferd. Test MRBS pålogging etter hver CMS-oppgradering.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

Wix-integrasjon bruker en nettsteds API-nøkkel og merke eller profilinformasjon. Hold API-legitimasjon utenfor depotet og bruk de smaleste tilgjengelige tillatelsene.

## Ekstern database

`db_ext` leser brukere fra en egen SQL-database. Konfigurer en dedikert skrivebeskyttet databasekonto der det er mulig, og velg riktig passordformat.

## Eksternt program

Metoden `ext` overfører autentiseringsarbeid til en konfigurert kjørbar fil. Behandle programmet og alle argumenter som sikkerhetssensitive. Unngå skallinterpolasjon, begrens filsystemtillatelser og logg aldri passord.

Bruk en tabell for argumenter med mellomrom i `ext` og `nw`. Strenger deles ved blanktegn, også innenfor anførselstegn.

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

POP3 med USER/PASS krever som standard en kryptert tilkobling.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Sjekkliste for utrulling

- Bekreft identitetsleverandør TLS.
- Kartadministratorer eksplisitt.
- Test utlogging og øktens utløp.
- Test deaktiverte og fjernede brukere.
- Definer atferd under leverandørens nedetid.
- Hold en gjenopprettingsprosedyre for konfigurasjonsfeil.
