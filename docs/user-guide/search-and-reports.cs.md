# Vyhledávání a zprávy

Vyhledávání pomáhá uživatelům najít rezervace. Přehledy poskytují strukturované výsledky pro určité časové období a lze je exportovat.

## Hledat

Vyhledávání použijte, když znáte část názvu rezervace, popisu, tvůrce nebo jiného indexovaného pole. Výsledky jsou stránkované; výchozí velikost stránky je řízena `$search["count"]`.

Soukromá pole a podrobnosti rezervace zůstávají pod kontrolou přístupu.

## Zprávy

Přehledy lze filtrovat podle:

- časové období;
- oblast nebo místnost;
- typ rezervace;
- tvůrce;
- popis nebo jiná rezervační pole; a
- vlastní pole přidaná do databáze.

Výchozí období hlášení je 60 dní v MRBS 1.12.2.

## Exportovat

V závislosti na sestavě a konfiguraci instalace lze výsledky stáhnout jako CSV, tabulkový procesor nebo jiné podporované formáty.

Záznamy kalendáře lze také exportovat jako data iCalendar. Toto je určeno pro výměnu s kalendářovými klienty a jinými plánovacími systémy.

## Veřejné zprávy

Správci mohou vystavit vybrané sestavy bez běžného ověřování pomocí klíčů sestav a seznamů povolených. Toto je ve výchozím nastavení zakázáno.

!!! warning

    Přístup k veřejným zprávám může odhalit informace o rezervaci. Před zveřejněním odkazu omezte povolené oblasti a místnosti, používejte neuhádnutelné klíče a ověřte výsledek bez přihlášení.