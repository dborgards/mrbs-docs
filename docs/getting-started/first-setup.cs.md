# Počáteční nastavení

Než otevřete MRBS běžným uživatelům, proveďte tyto kroky.

## Vytvořte prvního správce

Výchozí metoda ověřování je `db`. Při nové instalaci vás MRBS vyzve k vytvoření prvního účtu správce.

Použijte samostatný účet se silným heslem. Pro běžné rezervace vytvořte standardní uživatelské účty a účet správce nepoužívejte ke každodenní práci.

Pokud jste zvolili jiný způsob ověřování, nastavte před pokračováním přiřazení role správce. Viz kapitola [Ověřování](../authentication/index.md).

## Vytvořte oblast

**Oblast** sdružuje místnosti se společným umístěním, rozvrhem nebo pravidly rezervací. Může představovat například budovu, kancelář, kampus nebo skupinu zařízení.

1. Přihlaste se jako správce.
2. Otevřete **Místnosti**.
3. Přidejte oblast.
4. Nastavte její časové pásmo, provozní dobu, časové rozlišení a pravidla rezervací.
5. Uložte oblast.

Nastavení oblasti uložená v databázi platí právě pro tuto oblast. Změny v souboru `areadefaults.inc.php` nebo odpovídající změny v konfiguraci ovlivní pouze oblasti vytvořené později.

## Vytvořte místnost

Každý rezervovatelný zdroj je reprezentován jako místnost.

1. V části **Místnosti** otevřete příslušnou oblast.
2. Přidejte místnost.
3. Zadejte srozumitelný název a popis.
4. V případě potřeby přidejte kontaktní údaje nebo adresu správce.
5. Uložte místnost.

Místnosti mohou představovat více než jen fyzické zasedací místnosti – například vozidla, vybavení, stoly nebo výukové prostory.

## Proveďte zkušební rezervaci

Otevřete zobrazení kalendáře, vyberte dostupný časový úsek a vytvořte krátkou zkušební rezervaci. Ověřte, že:

- rezervace se objeví v očekávané místnosti a časovém pásmu;
- jiná překrývající se rezervace je zamítnuta;
- tvůrce může rezervaci upravit nebo smazat;
- správce může rezervaci spravovat;
- nakonfigurovaní příjemci e-mailu obdrží zprávu.

Po dokončení ověření testovací rezervaci smažte.

## Ověřte instalaci

Jako správce otevřete stránku **Nápověda** a ověřte, že:

- MRBS uvádí verzi 1.12.2;
- očekávaný databázový systém je připojen;
- zamýšlené metody ověřování a relace jsou aktivní;
- čas serveru a časové pásmo místnosti jsou správné; a
- jsou načtena požadovaná rozšíření PHP.

Poté zkontrolujte:

- [Bezpečnost](../operations/security.md)
- [Uživatelé a oprávnění](../admin-guide/users-and-permissions.md)
- [Pravidla rezervací](../admin-guide/booking-policies.md)
- [Upozornění e-mailem](../admin-guide/email.md)
