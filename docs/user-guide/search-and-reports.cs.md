# Vyhledávání a sestavy

Vyhledávání pomáhá uživatelům najít rezervace. Sestavy poskytují strukturované výsledky za určité období a lze je exportovat.

## Vyhledávání

Vyhledávání použijte, když znáte část názvu rezervace, popisu, tvůrce nebo jiného indexovaného pole. Výsledky jsou stránkované; výchozí velikost stránky je řízena `$search["count"]`.

Soukromá pole a podrobnosti rezervace zůstávají pod kontrolou přístupu.

## Sestavy

Přehledy lze filtrovat podle:

- období;
- oblast nebo místnost;
- typ rezervace;
- tvůrce;
- popis nebo jiná rezervační pole; a
- vlastní pole přidaná do databáze.

Výchozí období sestavy je v MRBS 1.14.2 nastaveno na 60 dní.

## Export

V závislosti na sestavě a konfiguraci instalace lze výsledky stáhnout ve formátu CSV, ve formátu tabulkového procesoru nebo v jiném podporovaném formátu.

Záznamy kalendáře lze také exportovat jako data iCalendar. Toto je určeno pro výměnu s kalendářovými klienty a jinými plánovacími systémy.

Export CSV přidává před text začínající znakem `=`, `+`, `-`, `@`, `TAB`, `CR` apostrof. Čísla se nemění.

```text
@team  →  '@team
-12    →  -12
```

## Veřejné sestavy

Správci mohou pomocí klíčů sestav a seznamů povolených položek zpřístupnit vybrané sestavy bez běžného přihlášení. Ve výchozím nastavení je tato funkce vypnuta.

!!! warning

    Veřejně dostupné sestavy mohou zpřístupnit údaje o rezervacích. Před zveřejněním odkazu omezte povolené oblasti a místnosti, použijte obtížně uhodnutelné klíče a výsledek zkontrolujte bez přihlášení.
