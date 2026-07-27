# První nastavení

Než otevřete MRBS běžným uživatelům, proveďte tyto kroky.

## Vytvořte prvního správce

Výchozí metoda ověřování je `db`. Při nové instalaci vás MRBS vyzve k vytvoření prvního administrátorského účtu.

Použijte jedinečný účet se silným heslem. Místo použití účtu správce pro každodenní práci vytvořte samostatné účty bez administrátora pro běžné rezervace.

Pokud jste vybrali jiný autentizační backend, definujte jeho mapování administrátora, než budete pokračovat. Viz [Autentizace](../authentication/index.md).

## Vytvořte oblast

**oblast** seskupuje pokoje, které sdílejí umístění, rozvrh nebo zásady rezervace. Mezi příklady patří budova, kancelář, kampus nebo sbírka zařízení.

1. Přihlaste se jako správce.
2. Otevřete **Místnosti**.
3. Přidejte oblast.
4. Nastavte jeho časové pásmo, otevírací dobu, časové rozlišení a zásady rezervace.
5. Uložte oblast.

Nastavení oblasti uložené v databázi platí pro tuto oblast. Změny `areadefaults.inc.php` nebo ekvivalentní přepsání ovlivní pouze oblasti vytvořené později.

## Vytvořte místnost

Každý rezervovatelný zdroj je reprezentován jako místnost.

1. Otevřete oblast z **Pokoje**.
2. Přidejte místnost.
3. Dejte mu jasný název a popis.
4. V případě potřeby přidejte kontaktní údaje nebo adresu správce.
5. Uložte místnost.

Místnosti mohou představovat více než jen fyzické zasedací místnosti – například vozidla, vybavení, stoly nebo výukové prostory.

## Proveďte zkušební rezervaci

Otevřete zobrazení kalendáře, vyberte dostupný časový úsek a vytvořte krátkou zkušební rezervaci. Ověřte, že:

- rezervace se objeví v očekávané místnosti a časovém pásmu;
- jiná překrývající se rezervace je zamítnuta;
- tvůrce může rezervaci upravit nebo smazat;
- správce jej může spravovat; a
- nakonfigurovaní příjemci e-mailu obdrží zprávu.

Po dokončení ověření testovací rezervaci smažte.

## Zkontrolujte instalaci

Jako správce otevřete **Help** a potvrďte:

- MRBS uvádí verzi 1.12.2;
- očekávaný databázový systém je připojen;
- zamýšlené metody ověřování a relace jsou aktivní;
- čas serveru a časové pásmo místnosti jsou správné; a
- jsou načteny požadované PHP rozšíření.

Pak zkontroluj:

- [Bezpečnost](../operations/security.md)
- [Uživatelé a oprávnění](../admin-guide/users-and-permissions.md)
- [Zásady rezervace](../admin-guide/booking-policies.md)
- [Upozornění e-mailem](../admin-guide/email.md)