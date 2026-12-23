# Externa identitetsleverantörer

MRBS 1.14.2 kan integreras med flera befintliga identitetssystem. Välj i första hand den metod som organisationen redan använder och stöder.

## CAS

Konfigurera CAS-värden, porten och sammanhanget och tillhandahåll en betrodd CA-certifikatsökväg.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Håll servervalidering aktiverad i produktionen.

## SAML

SAML support använder en befintlig SimpleSAMLphp-installation. Konfigurera dess absoluta sökväg, autentiseringskälla och attributmappning:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Mappa en oföränderlig, unik identitet till användarnamnet MRBS. Testa attribut frånvaro och förändringar samt den framgångsrika vägen.

## WordPress och Joomla

Dessa metoder laddar det omgivande CMS och återanvänder dess konton och roller. Konfigurera den relativa installationssökvägen och mappa uttryckligen användar- och administratörsroller.

Uppgraderingar av CMS kan påverka integrationsbeteendet. Testa MRBS inloggning efter varje CMS-uppgradering.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

Wix-integration använder en webbplats-API-nyckel och märke eller profilinformation. Håll API-referenser borta från arkivet och använd de smalaste tillgängliga behörigheterna.

## Extern databas

`db_ext` läser användare från en separat SQL-databas. Konfigurera ett dedikerat skrivskyddat databaskonto där det är möjligt och välj rätt lösenordsformat.

## Externt program

Metoden `ext` överför autentiseringsarbete till en konfigurerad körbar fil. Behandla programmet och varje argument som säkerhetskänsligt. Undvik skalinterpolation, begränsa filsystembehörigheter och logga aldrig lösenord.

För `ext` och `nw` ska argument med mellanslag anges i en array. Strängar delas vid blanktecken även inom citattecken.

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

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## POP3

POP3 med USER/PASS kräver som standard en krypterad anslutning.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Checklista för utrullning

- Verifiera identitetsleverantör TLS.
- Kartadministratörer uttryckligen.
- Testa utloggning och sessionen löper ut.
- Testa inaktiverade och borttagna användare.
- Definiera beteende under leverantörsavbrott.
- Håll en återställningsprocedur för konfigurationsfel.
