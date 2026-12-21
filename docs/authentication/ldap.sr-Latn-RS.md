# LDAP autentifikacija

LDAP autentifikacija proverava MRBS korisnike u LDAP direktorijumu kao što su OpenLDAP ili Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Mora se instalirati ekstenzija PHP LDAP.

## Podešavanja veze

Konfigurišite servere direktorijuma, verziju protokola, bezbednost transporta, osnovno razlikovno ime i filtere za pretragu u `config.inc.php`. Kopirajte relevantna podešavanja LDAP sa `systemdefaults.inc.php` pre nego što ih promenite.

Prijava na LDAP pomoću lozinke podrazumevano zahteva LDAPS ili StartTLS. Ako StartTLS ne uspe, veza se uvek odbija.

- LDAPS · `$ldap_host = 'ldaps://ldap.example.org';`
- StartTLS · `$ldap_host = 'ldap://ldap.example.org';` · `$ldap_tls = true;`

Instalirajte i proverite lanac sertifikata servera direktorijuma. Nemojte onemogućavati verifikaciju da biste zaobišli problem sa sertifikatom.

## Pretraga korisnika

Ime za prijavu se nalazi pomoću konfigurisanog korisničkog atributa i filtera. Izgledi direktorijuma se razlikuju, pa testirajte sa:

- normalan korisnik;
- administrator;
- korisnik van dozvoljene organizacione jedinice;
- onemogućen nalog; i
- korisničko ime koje sadrži važeće znakove koji nisu ASCII, ako je primenljivo.

[`ldap_escape()`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/web/lib/MRBS/Auth/AuthLdap.php)
· `LDAP_ESCAPE_FILTER` / `LDAP_ESCAPE_DN`

## Grupe i administratori

MRBS može da koristi atribute direktorijuma i članstvo u grupi da identifikuje ili opiše korisnike. Uverite se da ponašanje ugnežđene grupe odgovara vašem direktorijumu i dokumentu koje grupe daju MRBS administraciju.

## Mapiranje atributa

Opciona mapiranja mogu da preuzmu adrese e-pošte i prikazana imena:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Imena atributa i vraćeni formati variraju između LDAP implementacija.

## Bezbedno rešavanje problema

LDAP opcije za otklanjanje grešaka mogu otkriti detalje direktorijuma. Omogućite ih samo za ograničeni test, ograničite pristup izlazu i onemogućite ih odmah nakon toga.

Kada prijava ne uspe, proverite transport i sertifikate pre nego što promenite filtere za pretragu ili akreditive.
