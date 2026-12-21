# Zahteve

MRBS 1.14.0 je aplikacija PHP, ki uporablja MySQL, MariaDB ali PostgreSQL. Pred namestitvijo pripravite spletni strežnik in podatkovno zbirko.

## Podprta platforma

| Komponenta | Najmanjša | Priporočeno |
| --- | --- | --- |
| PHP | 7.2.5 | Trenutno podprta izdaja PHP |
| MySQL | 5.5.3 | 5.7.5 ali novejši |
| MariaDB | Združljiva izdaja MySQL | 10.0.2 ali novejši |
| PostgreSQL | 8.2 | Trenutno podprta izdaja PostgreSQL |
| Brskalnik | Sodoben brskalnik | JavaScript omogočen |

MRBS lahko deluje pod katerim koli spletnim strežnikom, ki ga podpira PHP. Apache, nginx z PHP-FPM in IIS so običajne izbire.

!!! note "Obseg različice"

    To so zahteve, objavljene z MRBS 1.14.0. Vaš operacijski sistem in prodajalec baze podatkov lahko zahteva novejše podprte različice.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md)

## Razširitve PHP

Namestite razširitev za bazo podatkov, ki jo nameravate uporabljati, skupaj z zahtevanimi in priporočenimi razširitvami spodaj.

| Razširitev | Stanje | Namen |
| --- | --- | --- |
| `iconv` | Obvezno | Pretvorba nabora znakov in internacionalizacija |
| `pdo_mysql` | Zahtevano za MySQL/MariaDB | Povezava z bazo podatkov |
| `pdo_pgsql` | Potrebno za PostgreSQL | Povezava z bazo podatkov |
| `intl` | Priporočeno | Oblikovanje in primerjanje, ki upošteva lokalne nastavitve |
| `mbstring` | Priporočeno | Ravnanje z večbajtnimi nizi |

Druge funkcije lahko zahtevajo dodatne razširitve. LDAP potrebe po preverjanju pristnosti `ldap`; Potrebe po preverjanju pristnosti IMAP `imap`; in nekatere integracije imajo svoje zahteve.

Preverite aktivno namestitev ukazne vrstice PHP z:

```console
php --version
php --modules
```

Spletni strežnik morda uporablja drugačno namestitev PHP. Po nastavitvi lahko skrbnik odpre **Help** v MRBS, da si ogleda različico PHP in naložene razširitve, ki jih uporablja spletna aplikacija.

## Dostop do baze podatkov

Ustvari:

- prazna zbirka podatkov za MRBS;
- račun baze podatkov MRBS, ki ga lahko uporabljate med izvajanjem; in
- poverilnice s pravicami za spreminjanje sheme za namestitev in nadgradnje.

Račun za nadgradnjo je lahko ločen od računa izvajalnega okolja z nižjimi pravicami. Pred nadgradnjo vedno varnostno kopirajte bazo podatkov.

## Preden nadaljujete

Moral bi vedeti:

- časovni pas sob, ki se rezervirajo;
- ali boste uporabili MySQL/MariaDB ali PostgreSQL;
- gostitelj baze podatkov, ime, uporabniško ime in geslo;
- javni URL, na katerem bo strežen MRBS; in
- ki ga [metoda avtentikacije](../authentication/index.md) nameravate uporabiti.

Nadaljujte z [Namestitev](installation.md).
