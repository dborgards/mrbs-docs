# Požiadavky

MRBS 1.14.2 je aplikácia PHP, ktorá používa MySQL, MariaDB alebo PostgreSQL. Pred inštaláciou pripravte webový server a databázu.

## Podporovaná platforma

| Komponent | Minimum | Odporúčané |
| --- | --- | --- |
| PHP | 7.2.5 | Aktuálne podporované vydanie PHP |
| MySQL | 5.5.3 | 5.7.5 alebo novší |
| MariaDB | Kompatibilné vydanie MySQL | 10.0.2 alebo novší |
| PostgreSQL | 8.2 | Aktuálne podporované vydanie PostgreSQL |
| Prehliadač | Moderný prehliadač | JavaScript povolený |

MRBS môže bežať pod akýmkoľvek webovým serverom podporovaným PHP. Apache, nginx s PHP-FPM a IIS sú bežné možnosti.

!!! note "Rozsah verzie"

    Toto sú požiadavky zverejnené s MRBS 1.14.2. Váš operačný systém a dodávateľ databázy môže použiť novšie podporované verzie.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## PHP rozšírenia

Nainštalujte rozšírenie pre databázu, ktorú chcete použiť, spolu s požadovanými a odporúčanými rozšíreniami uvedenými nižšie.

| Rozšírenie | Stav | Účel |
| --- | --- | --- |
| `iconv` | Povinné | Konverzia znakovej sady a internacionalizácia |
| `pdo_mysql` | Vyžaduje sa pre MySQL/MariaDB | Pripojenie k databáze |
| `pdo_pgsql` | Vyžaduje sa pre PostgreSQL | Pripojenie k databáze |
| `intl` | Odporúčané | Formátovanie a porovnávanie s ohľadom na miestne nastavenia |
| `mbstring` | Odporúčané | Spracovanie viacbajtových reťazcov |

Ďalšie funkcie môžu vyžadovať ďalšie rozšírenia. LDAP potreby autentifikácie `ldap`; Potrebuje overenie IMAP `imap`; a niektoré integrácie majú svoje vlastné požiadavky.

Skontrolujte aktívnu inštaláciu príkazového riadka PHP pomocou:

```console
php --version
php --modules
```

Webový server môže používať inú inštaláciu PHP. Po nastavení môže správca otvoriť **Help** v MRBS a zobraziť verziu PHP a načítané rozšírenia používané webovou aplikáciou.

## Prístup k databáze

Vytvoriť:

- prázdna databáza pre MRBS;
- databázový účet MRBS možno použiť za behu; a
- poverenia s právami na zmenu schémy pre inštaláciu a aktualizácie.

Účet na aktualizáciu môže byť oddelený od účtu aplikácie s nižšími oprávneniami. Pred aktualizáciou databázu vždy zálohujte.

## Pred pokračovaním

Mali by ste vedieť:

- časové pásmo rezervovaných miestností;
- či budete používať MySQL/MariaDB alebo PostgreSQL;
- hostiteľ databázy, meno, používateľské meno a heslo;
- verejná adresa URL, na ktorej bude MRBS doručené; a
- ktoré [autentifikačná metóda](../authentication/index.md) plánujete použiť.

Pokračujte s [Inštalácia](installation.md).
