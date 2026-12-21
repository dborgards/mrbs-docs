# Külső identitásszolgáltatók

MRBS 1.14.0 több meglévő identitásrendszerrel is integrálható. Részesítse előnyben a szervezete által már működtetett és támogatott módszert.

## CAS

Konfigurálja a CAS gazdagépet, portot és környezetet, és adjon meg egy megbízható CA-tanúsítvány elérési utat.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Tartsa engedélyezve a szerver érvényesítését az éles környezetben.

## SAML

A SAML támogatás egy meglévő SimpleSAMLphp telepítést használ. Állítsa be az abszolút elérési utat, a hitelesítési forrást és az attribútum-leképezést:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Rendeljen egy megváltoztathatatlan, egyedi identitást az MRBS felhasználónévhez. Tesztelje az attribútum hiányát és változásait, valamint a sikeres elérési utat.

## WordPress és Joomla

Ezek a módszerek betöltik a környező CMS-t, és újra felhasználják annak fiókjait és szerepköreit. Konfigurálja a relatív telepítési útvonalat, és kifejezetten leképezi a felhasználói és rendszergazdai szerepköröket.

A CMS frissítései hatással lehetnek az integrációs viselkedésre. Minden CMS-frissítés után tesztelje az MRBS bejelentkezést.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

A Wix-integráció egy webhely API-kulcsot és jelvény- vagy profilinformációkat használ. Tartsa távol az API-hitelesítő adatokat a tárhelytől, és használja a legszűkebb elérhető engedélyeket.

## Külső adatbázis

`db_ext` külön SQL adatbázisból olvassa be a felhasználókat. Konfiguráljon egy dedikált csak olvasható adatbázisfiókot, ahol lehetséges, és válassza ki a megfelelő jelszóformátumot.

## Külső program

A `ext` metódus átadja a hitelesítési munkát egy konfigurált végrehajtható fájlnak. Kezelje a programot és minden érvet biztonságra érzékenyként. Kerülje a shell-interpolációt, korlátozza a fájlrendszer-engedélyeket, és soha ne naplózza a jelszavakat.

Az `ext` és `nw` esetén a szóközt tartalmazó argumentumokat tömbben adja meg. A szöveg idézőjelek között is a térközöknél válik szét.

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

A POP3 USER/PASS hitelesítés alapértelmezés szerint titkosított kapcsolatot igényel.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Közzétételi ellenőrzőlista

- A személyazonosság-szolgáltató igazolása TLS.
- A térképadminisztrátorok kifejezetten.
- Tesztelje a kijelentkezést és a munkamenet lejártát.
- Teszt letiltott és eltávolított felhasználók.
- Határozza meg a szolgáltatói állásidő alatti viselkedést.
- Tartsa be a helyreállítási eljárást a konfigurációs hibákhoz.