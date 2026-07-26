# Odpravljanje težav

Začnite s simptomom, nato preverite ustrezno plast, ne da bi razkrili poverilnice.

## Prazna stran ali napaka strežnika

1. Preverite spletni strežnik in dnevnike napak PHP.
2. Potrdite, da različica PHP izpolnjuje zahtevo.
3. Preverite sintakso PHP:

   ```console
   php -l config.inc.php
   ```

4. Preverite dovoljenja za datoteke in vključeno pot PHP.
5. Potrdite, da so zahtevane razširitve naložene.

## Povezava z bazo podatkov ne uspe

Preverite `$dbsys`, gostitelja, vrata, ime baze podatkov, uporabniško ime, geslo in predpono tabele. Potrdite, da je nameščen ustrezni gonilnik PDO in preizkusite dostop do omrežja ali vtičnice iz gostitelja aplikacije.

Ne prilepite produkcijskih poverilnic v težavo.

## Prijava ne uspe

Ugotovite, ali je napaka pri obravnavanju seje ali preverjanju poverilnic. Nato preverite:

- konfigurirana `$auth["session"]` in `$auth["type"]`;
- razpoložljivost ponudnika identitete in TLS;
- uporabniški filtri, vloge, skupine ali atributi;
- onemogočeni ali potečeni računi; in
- PHP razširitve, ki jih zahteva zaledje.

Ohranite ločen postopek obnovitve za skrbniški dostop.

## Časi so napačni

Preverite časovni pas sobe, časovni pas območja, globalni časovni pas `$timezone`, PHP in prehod na poletni čas. Uporabite časovni pas sob, ne nujno strežnika ali skrbnika.

## E-pošta ne prispe

Preverite omogočen dogodek in vlogo prejemnika, nato pa preverite naslov pošiljatelja, zaledje, SMTP transport, preverjanje pristnosti, TLS in dnevnike poštnega strežnika. Ločeno preizkusite ustvarjanje, spreminjanje in brisanje.

## Sprememba konfiguracije nima učinka

Pogosti vzroki vključujejo:

- urejanje privzete datoteke namesto `config.inc.php`;
- spreminjanje privzetih nastavitev območja, ko ima obstoječe območje nastavitve baze podatkov;
- urejanje druge razmestitve ali mesta v večstranskem načinu;
- PHP predpomnjenje opcijske kode; in
- kasnejša konfiguracijska dodelitev preglasi prejšnjo.

## Zberite uporabno diagnostiko

Zabeležite različico MRBS, različico PHP, vrsto baze podatkov, ustrezni seznam razširitev, natančno napako, prizadeto stran in minimalno reprodukcijo. Uredite poverilnice, identifikatorje sej, e-poštne naslove in podatke o zasebnih rezervacijah.