# Vyberte metodu ověření

Autentizace odpovídá na dvě samostatné otázky:

1. **Metoda relace:** jak MRBS získá a zapamatuje si identitu uživatele.
2. **Metoda ověření:** jak MRBS ověřuje přihlašovací údaje.

Výchozí hodnoty jsou PHP relace a ověřování databáze:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

## Úrovně přístupu

MRBS rozpozná neznámé uživatele, ověřené uživatele a správce. Autentizace stanoví identitu; konfigurace nebo vybraný backend určuje úroveň přístupu.

## Dostupné metody v 1.12.2

| Metoda | Použijte, když |
| --- | --- |
| `db` | MRBS by měl spravovat své vlastní uživatele a hesla |
| `db_ext` | Uživatelé jsou uloženi v jiné SQL databázi |
| `ldap` | Organizace má LDAP nebo Active Directory |
| `imap`, `imap_php`, `pop3`, `smtp` | Poštovní server ověřuje přihlašovací údaje |
| `cas` | Organizace používá službu jednotného přihlášení CAS |
| `saml` | Poskytovatel identity SAML je dostupný prostřednictvím SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS by měl používat existující identitu webu |
| `config` | Stačí malý, místně nakonfigurovaný seznam uživatelů |
| `ext` | Důvěryhodný externí program provádí ověření |
| `none` | Není vyžadováno žádné ověření pověření |

!!! warning

    Nevybírejte metodu ověřování pouze proto, že ji lze snadno povolit. Zvažte vlastnictví hesla, životní cyklus účtu, zabezpečení přenosu, mapování správce a postupy obnovy.

## Průvodce rozhodováním

- Pro samostatnou instalaci začněte s [autentizace databáze](database.md).
- Pro adresář spravované organizace použijte [LDAP](ldap.md).
- Zavedené jednotné přihlášení viz [externí poskytovatelé identity](external.md).
- Vyhněte se `config` pro rozsáhlé instalace nebo instalace směřující k internetu.
- Používejte `none` pouze tam, kde jsou akce rezervace záměrně neomezené a jiné ovládací prvky poskytují adekvátní hranici.

## Otestujte před spuštěním

Ověřte úspěšné a neúspěšné přihlášení, odhlášení, vypršení platnosti relace, deaktivované účty, mapování administrátora a chování, když je poskytovatel identity nedostupný.

Udržujte zdokumentovanou cestu obnovy, aby chyba konfigurace poskytovatele identity trvale nezablokovala všechny správce.