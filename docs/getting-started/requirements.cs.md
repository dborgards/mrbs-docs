# Požadavky

MRBS 1.12.2 je aplikace PHP podporovaná MySQL, MariaDB nebo PostgreSQL. Před instalací souborů připravte aplikační server a databázi.

## Podporovaná platforma

| Komponenta | Minimální | Doporučeno |
| --- | --- | --- |
| PHP | 7.2.5 | Aktuálně podporované vydání PHP |
| MySQL | 5.5.3 | 5.7.5 nebo novější |
| MariaDB | Kompatibilní vydání MySQL | 10.0.2 nebo novější |
| PostgreSQL | 8.2 | Aktuálně podporované vydání PostgreSQL |
| Prohlížeč | Moderní prohlížeč | JavaScript povolen |

MRBS může běžet pod jakýmkoli webovým serverem podporovaným PHP. Apache, nginx s PHP-FPM a IIS jsou běžné volby.

!!! note "Rozsah verze"

    Toto jsou požadavky zveřejněné s MRBS 1.12.2. Váš operační systém a dodavatel databáze mohou vyžadovat novější podporované verze.

## PHP rozšíření

Nainstalujte rozšíření pro databázi, kterou chcete používat, spolu s požadovanými a doporučenými rozšířeními níže.

| Rozšíření | Stav | Účel |
| --- | --- | --- |
| `iconv` | Povinné | Konverze znakové sady a internacionalizace |
| `pdo_mysql` | Vyžadováno pro MySQL/MariaDB | Připojení k databázi |
| `pdo_pgsql` | Požadováno pro PostgreSQL | Připojení k databázi |
| `intl` | Doporučeno | Formátování a řazení podle národního prostředí |
| `mbstring` | Doporučeno | Manipulace s vícebajtovými řetězci |

Další funkce mohou vyžadovat další rozšíření. LDAP potřeby autentizace `ldap`; Vyžaduje autentizaci IMAP `imap`; a některé integrace mají své vlastní požadavky.

Zkontrolujte aktivní instalaci příkazového řádku PHP pomocí:

```console
php --version
php --modules
```

Webový server může používat jinou instalaci PHP. Po nastavení může správce otevřít **Help** v MRBS a zobrazit verzi PHP a načtená rozšíření používaná webovou aplikací.

## Přístup k databázi

Vytvořit:

- prázdná databáze pro MRBS;
- databázový účet MRBS lze používat za běhu; a
- přihlašovací údaje s právy ke změně schématu pro instalaci a upgrady.

Upgradovací účet může být oddělený od méně privilegovaného runtime účtu. Před upgradem vždy zálohujte databázi.

## Než budete pokračovat

Měli byste vědět:

- časové pásmo rezervovaných pokojů;
- zda budete používat MySQL/MariaDB nebo PostgreSQL;
- hostitele databáze, jméno, uživatelské jméno a heslo;
- veřejné URL, na kterém bude MRBS obsluhováno; a
- které [autentizační metoda](../authentication/index.md) hodláte použít.

Pokračujte s [Instalace](installation.md).
