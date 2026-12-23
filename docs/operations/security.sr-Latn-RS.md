# Bezbednost

Bezbednost sistema zavisi od veb servera, PHP, baze podataka, MRBS konfiguracije i izabranog provajdera identiteta.

## Održavajte softver ažurnim

- **1.14.2** · MRBS zanemaruje stari, javno poznati ključ za potpisivanje i podrazumevano vezuje sesije sa kolačićima za IP adresu klijenta.
- **1.14.1** · MRBS blokira preusmeravanja na druge sajtove putem izmenjenih veza za prijavu.
- **1.14.0** · Ova verzija otklanja XSS propuste u porukama pri uvozu kalendara i u prikazu za štampu u DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Uklonite stare kopije datoteke `checklang.php` iz veb direktorijuma.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 beleške o izdanju](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Čuvajte PHP, bazu podataka, veb server i operativni sistem unutar podržanih životnih ciklusa dobavljača.

## Zaštitite konfiguraciju i transport

- Poslužite MRBS preko HTTPS.
- Ograničite pristup na `config.inc.php`.
- Držite bazu podataka, SMTP, LDAP i API akreditive van kontrole izvora.
- Verifikujte TLS ravnopravne računare i imena hostova.
- Rotirajte akreditive nakon sumnje na izlaganje.

## Privilegije baze podataka

Koristite namenski nalog baze podataka za vreme izvršavanja. Dajte samo privilegije koje zahteva aplikacija. Koristite poseban nalog za promenu šeme za nadogradnje gde je to operativno praktično.

Rezervne kopije sadrže podatke o rezervacijama i korisnicima i zahtevaju istu zaštitu kao proizvodna baza podataka.

## Javni pristup

Eksplicitno pregledajte ponašanje odjavljenog:

- preglednost detalja rezervacije;
- privatne rezervacije;
- pretraga i javni izveštaji;
- režim kioska;
- izvoz kalendara; i
- registraciona imena.

Koristite `$auth['deny_public_access']` kada sav pristup zahteva sesiju.

## Instalacione datoteke

Nemojte izlagati testne uslužne programe, SKL skripte, rezervne kopije, evidencije ili kopije konfiguracije preko veb servera. Fajlovi kao što je `testdata.php` su za testiranje i ne smeju ostati javno dostupni.

## Logging

Evidentirajte operativne greške bez akreditiva ili privatnog sadržaja rezervacije. Evidentiranje akreditiva je podrazumevano onemogućeno i trebalo bi da ostane onemogućeno:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

MRBS podrazumevano u dnevniku grešaka prikriva korisnička imena, lozinke i ključeve za promenu lozinke i izveštaje u GET i POST podacima.

## Rutinski pregled

Redovno pregledajte:

- administratorski nalozi;
- kontakti administratora područja i prostorija;
- ključevi javnih izveštaja;
- tajne provajdera identiteta;
- backup restauracija;
- ažuriranja zavisnosti i izdanja; i
- evidencije veba i aplikacija za neočekivani pristup.
