# Politika rezervacije

Pravila rezervisanja prvenstveno se podešavaju za svaku oblast. Njima definišite način rada umesto da se oslanjate na to da će ih korisnici zapamtiti.

## Vremenske granice

Oblasti mogu definisati:

- minimalno i maksimalno obaveštenje za kreiranje rezervacije;
- minimalno i maksimalno obaveštenje za brisanje rezervacije;
- maksimalno trajanje rezervacije;
- najraniji i najnoviji dozvoljeni datum rezervacije;
- dozvoljeni radni dani i praznici; i
- kada se rezervacija otvori u režimu perioda.

## Ograničenja upotrebe

MRBS može ograničiti korisnikov broj rezervacija ili ukupno rezervisano vreme tokom dana, nedelje, meseca, godine ili svih budućih rezervacija.

Ograničenja postoje na području i globalnom obimu. Dokumentujte rezultujuću politiku za korisnike, posebno kada se primenjuje nekoliko ograničenja odjednom.

## Istovremene rezervacije

Podrazumevano, soba ne može da sadrži preklapajuće rezervacije. Dodatne smernice mogu sprečiti korisnika da istovremeno vrši rezervacije u svim sobama ili oblastima.

## Odobrenje

Kada je odobrenje omogućeno, odgovorni administratori pregledaju rezervacije pre nego što budu odobrene. Konfigurišite primaoce obaveštenja i proverite da li su rezervacije na čekanju vidljive pravim ljudima.

## Ponašanje administratora

Administratori tradicionalno zaobilaze neke politike. MRBS 1.14.0 uključuje konfiguraciju koja zahteva i da se administratori pridržavaju politike rezervacije.

Koristite ovo kada politika predstavlja stvarno operativno ili sigurnosno ograničenje, a ne pravilo pogodnosti.

## Izuzeci od politike

Određeni tipovi rezervacija mogu biti izuzeti od izabranih ograničenja. Neka izuzeci budu uski i dokumentujte zašto postoje.

Kada se promeni tip rezervacije, obrazac ponovo proverava maksimalno trajanje. Zasebno podesite izuzetke za sate i periode.

```php
$exempt_types['max_duration_secs'] = ['A'];
$exempt_types['max_duration_periods'] = ['B'];
```

## Testirajte granične slučajeve

Za svako važno pravilo, testirajte:

- tačno na dozvoljenoj granici;
- samo izvan granice;
- ponavljajuća serija;
- višednevna rezervacija;
- normalan korisnik;
- administrator; i
- rezervacija se pomera između oblasti.
