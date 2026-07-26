# Válasszon hitelesítési módot

A hitelesítés két külön kérdésre ad választ:

1. **Session metódus:** hogyan szerzi meg és emlékszik meg a MRBS a felhasználói azonosságot.
2. **Hitelesítési módszer:** hogyan MRBS ellenőrzi a hitelesítő adatokat.

Az alapértelmezett értékek a PHP szekciók és az adatbázis-hitelesítés:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

## Hozzáférési szintek

MRBS felismeri az ismeretlen felhasználókat, hitelesített felhasználókat és rendszergazdákat. A hitelesítés azonosítja a személyazonosságot; konfiguráció vagy a kiválasztott háttér határozza meg a hozzáférési szintet.

## Elérhető módszerek az 1.12.2

| Módszer | Használja mikor |
| --- | --- |
| `db` | A MRBS saját felhasználóit és jelszavait kell kezelnie |
| `db_ext` | A felhasználók egy másik SQL adatbázisban vannak tárolva |
| `ldap` | A szervezet rendelkezik LDAP vagy Active Directory-val |
| `imap`, `imap_php`, `pop3`, `smtp` | A levelezőszerver ellenőrzi a hitelesítő adatokat |
| `cas` | A szervezet CAS egyszeri bejelentkezési szolgáltatást használ |
| `saml` | A SAML identitásszolgáltató elérhető a SimpleSAMLphp-n keresztül |
| `joomla`, `wordpress`, `wix` | MRBS meglévő webhely-identitást kell használnia |
| `config` | Egy kicsi, helyileg konfigurált felhasználói lista elegendő |
| `ext` | Egy megbízható külső program végez ellenőrzést |
| `none` | Nincs szükség hitelesítő adatok ellenőrzésére |

!!! warning

    Ne csak azért válasszon hitelesítési módot, mert könnyen engedélyezhető. Fontolja meg a jelszó tulajdonjogát, a fiók életciklusát, a szállítási biztonságot, a rendszergazdai leképezést és a helyreállítási eljárásokat.

## Döntési útmutató

- Önálló telepítés esetén kezdje a következővel: [adatbázis hitelesítés](database.md).
- Felügyelt szervezeti címtárhoz használja a [LDAP](ldap.md) számot.
- A létrehozott egyszeri bejelentkezésről lásd: [külső identitásszolgáltatók](external.md).
- Kerülje a `config` jelet nagyméretű vagy internetkapcsolatos telepítéseknél.
- Csak akkor használja a `none` számot, ha a foglalási műveletek szándékosan nincsenek korlátozva, és más vezérlők megfelelő határt biztosítanak.

## Tesztelje a közzététel előtt

Ellenőrizze a sikeres és sikertelen bejelentkezést, kijelentkezést, a munkamenet lejártát, a letiltott fiókokat, a rendszergazdai leképezést és a viselkedést, ha az identitásszolgáltató nem érhető el.

Tartson dokumentált helyreállítási útvonalat, hogy az identitásszolgáltató konfigurációs hibája ne zárjon ki véglegesen minden rendszergazdát.