# Uživatelé a oprávnění

MRBS používá tři úrovně přístupu:

| Úroveň | Význam | Typické schopnosti |
| --- | --- | --- |
| 0 | Neznámý uživatel | Zobrazení informací povolených veřejnosti |
| 1 | Ověřený uživatel | Vytvářejte rezervace a spravujte své vlastní rezervace |
| 2 | Správce | Spravujte pokoje, oblasti, uživatele a rezervace ostatních uživatelů |

Přesná oprávnění závisí na ověření, relaci a nastavení zásad rezervace.

## Uživatelé databáze

Při výchozí autentizační metodě `db` jsou uživatelé a úrovně přístupu uloženy v databázi MRBS a spravovány prostřednictvím uživatelského administračního rozhraní.

Správci mohou vytvářet uživatele, měnit úrovně přístupu, resetovat hesla a spravovat chráněná pole profilu.

## Externí uživatelé

Pomocí LDAP, SAML, WordPress, Joomla nebo jiného externího poskytovatele jsou přihlašovací údaje spravovány mimo MRBS. MRBS stále potřebuje způsob, jak identifikovat správce, obvykle prostřednictvím konfigurace, externích skupin, rolí nebo atributů.

Nevytvářejte duplicitní místní přihlašovací údaje, pokud je zdrojem pravdy externí poskytovatel.

## Správci oblastí a místností

Oblastní a místní kontakty mohou přijímat oznámení a v závislosti na zásadách spravovat rezervace svých zdrojů. Pomocí těchto rolí můžete delegovat každodenní práci bez udělování správy v rámci celého systému.

## Omezit schopnosti

MRBS 1.12.2 obsahuje nastavení pro omezení:

- veřejný přístup;
- kdo může vytvářet rezervace;
- opakované, vícedenní nebo vícepokojové rezervace;
- kopírování rezervací jiných uživatelů;
- viditelnost ostatních uživatelů a registrujících se;
- registrace jménem jiného uživatele;
- výjimky správce z rezervačních zásad; a
- typy rezervací vyhrazené pro administrátory.

Zkontrolujte tyto ovládací prvky společně, nikoli je povolujte samostatně.

## Princip nejmenšího privilegia

- Udržujte malý počet správců systému.
- Kde je to možné, používejte oddělené účty správce a normální účty.
- Jakmile se změní povinnosti, okamžitě odeberte přístup.
- Chraňte reset hesla a nastavení e-mailu.
- Testujte veřejné a ověřené pohledy samostatně.