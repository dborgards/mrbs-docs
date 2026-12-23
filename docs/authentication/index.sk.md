# Vyberte metódu overenia

Overovanie používateľov zahŕňa dve samostatné otázky:

1. **Metóda relácie:** ako MRBS získa a zapamätá si identitu používateľa.
2. **Metóda overenia:** ako MRBS overuje poverenia.

Predvolené hodnoty sú PHP relácií a autentifikácia databázy:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Relácie s cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Úrovne prístupu

MRBS rozlišuje neznámych používateľov, autentifikovaných používateľov a správcov. Autentifikácia určí identitu; konfigurácia a zvolená metóda určia úroveň prístupu.

## Dostupné metódy v 1.14.2

| Metóda | Použite, keď |
| --- | --- |
| `db` | MRBS by mal spravovať svojich vlastných používateľov a heslá |
| `db_ext` | Používatelia sú uložení v inej SQL databáze |
| `ldap` | Organizácia má LDAP alebo Active Directory |
| `imap`, `imap_php`, `pop3` | Poštový server overuje poverenia |
| `cas` | Organizácia používa službu jednotného prihlásenia CAS |
| `saml` | Poskytovateľ identity SAML je dostupný prostredníctvom SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS by mal používať existujúcu identitu lokality |
| `config` | Stačí malý, lokálne nakonfigurovaný zoznam používateľov |
| `ext` | Overenie vykoná dôveryhodný externý program |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Nevyžaduje sa overenie poverení |

Metóda `config` už neobsahuje vzorové účty. V súbore `config.inc.php` nastavte vlastných používateľov v `$auth['user']`.

[POP3](external.md#pop3) s USER/PASS predvolene vyžaduje šifrované spojenie.

!!! warning

    Nevyberajte metódu autentifikácie len preto, že ju možno jednoducho povoliť. Zvážte vlastníctvo hesla, životný cyklus účtu, zabezpečenie prenosu, mapovanie správcu a postupy obnovy.

## Sprievodca rozhodovaním

- Pre samostatnú inštaláciu začnite s [autentifikácia databázy](database.md).
- Pre adresár spravovanej organizácie použite [LDAP](ldap.md).
- Zriadené jednotné prihlásenie nájdete na [externých poskytovateľov identity](external.md).
- Vyhnite sa `config` pre rozsiahle inštalácie alebo inštalácie orientované na internet.
- `none` používajte len vtedy, ak sú rezervačné akcie zámerne neobmedzené a iné ovládacie prvky poskytujú primeranú hranicu.

## Otestujte pred zavedením

Overte úspešné a neúspešné prihlásenie, odhlásenie, uplynutie platnosti relácie, deaktivované účty, mapovanie administrátora a správanie, keď je poskytovateľ identity nedostupný.

Udržujte zdokumentovanú cestu obnovy, aby chyba konfigurácie poskytovateľa identity natrvalo nezablokovala každého správcu.
