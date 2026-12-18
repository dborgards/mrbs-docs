# Varnost

Varnost sistema je odvisna od spletnega strežnika, PHP, podatkovne zbirke, konfiguracije MRBS in izbranega ponudnika identitete.

## Naj bo programska oprema posodobljena

Pri uvozu koledarja MRBS pred prikazom kodira imena datotek za zaščito pred XSS.

[GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp) · [MRBS Opombe ob izdaji 1.13.3](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/SECURITY.md)

Ohranite PHP, bazo podatkov, spletni strežnik in operacijski sistem znotraj podprtih življenjskih ciklov prodajalca.

## Zaščitite konfiguracijo in transport

- Postrezite MRBS nad HTTPS.
- Omejite dostop na `config.inc.php`.
- Poverilnice baze podatkov, SMTP, LDAP in API-ja naj bodo izven nadzora vira.
- Preverite TLS vrstnike in imena gostiteljev.
- Po sumu izpostavljenosti zamenjajte poverilnice.

## Privilegiji baze podatkov

Uporabite namenski račun baze podatkov izvajalnega okolja. Dodelite samo privilegije, ki jih zahteva aplikacija. Uporabite ločen račun za spreminjanje sheme za nadgradnje, kjer je operativno praktično.

Varnostne kopije vsebujejo podatke o rezervacijah in uporabnikih ter zahtevajo enako zaščito kot produkcijska baza podatkov.

## Javni dostop

Izrecno preglejte odjavljeno vedenje:

- vidnost podrobnosti rezervacije;
- zasebne rezervacije;
- iskanje in javna poročila;
- način kioska;
- izvoz koledarjev; in
- registracijska imena.

Uporabite `$auth['deny_public_access']`, ko mora biti za ves dostop potrebna seja.

## Namestitvene datoteke

Ne izpostavljajte testnih pripomočkov, skriptov SQL, varnostnih kopij, dnevnikov ali konfiguracijskih kopij prek spletnega strežnika. Datoteke, kot je `testdata.php`, so za testiranje in ne smejo ostati javno dostopne.

## Sečnja

Beležite operativne napake brez poverilnic ali vsebine zasebne rezervacije. Beleženje poverilnic je privzeto onemogočeno in mora ostati onemogočeno:

```php
$auth['log_credentials'] = false;
```

## Rutinski pregled

Redno pregledujte:

- skrbniški računi;
- stiki skrbnika področja in sobe;
- javni ključi poročil;
- skrivnosti ponudnika identitete;
- obnovitev varnostne kopije;
- posodobitve odvisnosti in izdaje; in
- spletne in aplikacijske dnevnike za nepričakovan dostop.
