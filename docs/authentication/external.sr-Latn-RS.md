# Eksterni dobavljači identiteta

MRBS 1.14.0 može da se poveže sa više postojećih sistema za upravljanje identitetima. Prednost dajte metodu koji vaša organizacija već koristi i podržava.

## CAS

Konfigurišite CAS host, port i kontekst i obezbedite putanju pouzdanog CA sertifikata.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Neka provera servera bude omogućena u proizvodnji.

## SAML

SAML podrška koristi postojeću instalaciju SimpleSAMLphp. Konfigurišite njegovu apsolutnu putanju, izvor autentifikacije i mapiranje atributa:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Mapirajte nepromenljivi, jedinstveni identitet u korisničko ime MRBS. Odsustvo i promene atributa testa, kao i uspešan put.

## VordPress i Joomla

Ove metode učitavaju okolni CMS i ponovo koriste njegove naloge i uloge. Konfigurišite relativnu putanju instalacije i eksplicitno mapirajte korisničke i administratorske uloge.

Nadogradnje CMS-a mogu uticati na ponašanje integracije. Testirajte MRBS prijavu nakon svake nadogradnje CMS-a.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Vik

Vik integracija koristi ključ API sajta i značku ili informacije o profilu. Držite API akreditive van spremišta i koristite najuže dostupne dozvole.

## Eksterna baza podataka

`db_ext` čita korisnike iz zasebne SKL baze podataka. Konfigurišite namenski nalog baze podataka samo za čitanje gde je to moguće i izaberite ispravan format lozinke.

## Eksterni program

Metoda `ext` prosleđuje rad na autentifikaciji konfigurisanom izvršnom fajlu. Tretirajte program i svaki argument kao bezbednosno osetljiv. Izbegavajte interpolaciju ljuske, ograničite dozvole sistema datoteka i nikada ne evidentirajte lozinke.

Za `ext` i `nw` prosledite argumente sa razmacima u nizu. Tekst se deli na belinama čak i unutar navodnika.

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

POP3 sa USER/PASS podrazumevano zahteva šifrovanu vezu.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Kontrolna lista za uvođenje

- Potvrdite dobavljača identiteta TLS.
- Administratori mape eksplicitno.
- Testirajte odjavu i istekne sesija.
- Testirajte onemogućene i uklonjene korisnike.
- Definišite ponašanje tokom zastoja dobavljača.
- Zadržite proceduru oporavka za greške u konfiguraciji.
