# Zahtevi

MRBS 1.14.2 je PHP aplikacija koja koristi MySQL, MariaDB ili PostgreSQL. Pre instalacije pripremite veb server i bazu podataka.

## Podržana platforma

| Komponenta | Minimum | Preporučeno |
| --- | --- | --- |
| PHP | 7.2.5 | Trenutno podržano izdanje PHP |
| MySQL | 5.5.3 | 5.7.5 ili noviji |
| MariaDB | Kompatibilno izdanje MySQL | 10.0.2 ili noviji |
| PostgreSQL | 8.2 | Trenutno podržano izdanje PostgreSQL |
| Brovser | Moderan pretraživač | JavaScript je omogućen |

MRBS može da radi pod bilo kojim veb serverom koji podržava PHP. Apache, ngink sa PHP-FPM i IIS su uobičajeni izbori.

!!! note „Opseg verzije“

    Ovo su zahtevi objavljeni sa MRBS 1.14.2. Prodavac vašeg operativnog sistema i baze podataka može nametnuti novije podržane verzije.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## Ekstenzije PHP-a

Instalirajte proširenje za bazu podataka koju nameravate da koristite, zajedno sa potrebnim i preporučenim ekstenzijama u nastavku.

| Produžetak | Status | Svrha |
| --- | --- | --- |
| `iconv` | Obavezno | Konverzija skupa znakova i internacionalizacija |
| `pdo_mysql` | Obavezno za MySQL/MariaDB | Veza sa bazom podataka |
| `pdo_pgsql` | Obavezno za PostgreSQL | Veza sa bazom podataka |
| `intl` | Preporučeno | Formatiranje i upoređivanje sa svešću o lokalnom nivou |
| `mbstring` | Preporučeno | Rukovanje višebajtnim stringovima |

Druge funkcije mogu zahtevati dodatna proširenja. LDAP potrebe za autentifikacijom `ldap`; Potrebna je IMAP autentikacija `imap`; a neke integracije imaju svoje zahteve.

Proverite aktivnu instalaciju komandne linije PHP pomoću:

```console
php --version
php --modules
```

Veb server može da koristi drugačiju PHP instalaciju. Nakon podešavanja, administrator može da otvori **Pomoć** u MRBS da vidi verziju PHP i učitane ekstenzije koje koristi veb aplikacija.

## Pristup bazi podataka

Kreiraj:

- prazna baza podataka za MRBS;
- nalog baze podataka MRBS može da se koristi tokom izvršavanja; i
- akreditive sa pravima promene šeme za instalaciju i nadogradnju.

Nalog za nadogradnju može biti odvojen od naloga za vreme izvršavanja sa nižim privilegijama. Uvek napravite rezervnu kopiju baze podataka pre nadogradnje.

## Pre nego što nastavite

Trebalo bi da znate:

- vremenska zona soba koje se rezervišu;
- da li ćete koristiti MySQL/MariaDB ili PostgreSQL;
- host baze podataka, ime, korisničko ime i lozinka;
- javni URL na kome će MRBS biti isporučen; i
- koji [metod autentifikacije](../authentication/index.md) nameravate da koristite.

Nastavite sa [Instalacija](installation.md).
