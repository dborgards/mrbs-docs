# Válasszon hitelesítési módot

A hitelesítés két külön kérdésre ad választ:

1. **Munkamenet-módszer:** hogyan veszi át és őrzi meg az MRBS a felhasználó személyazonosságát.
2. **Hitelesítési módszer:** hogyan MRBS ellenőrzi a hitelesítő adatokat.

Az alapértelmezett értékek a PHP szekciók és az adatbázis-hitelesítés:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Sütialapú munkamenetek](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Hozzáférési szintek

Az MRBS megkülönbözteti a nem hitelesített felhasználókat, a hitelesített felhasználókat és a rendszergazdákat. A hitelesítés igazolja a személyazonosságot; a konfiguráció vagy a kiválasztott hitelesítési mód határozza meg a hozzáférési szintet.

## Elérhető módszerek az 1.14.2

| Módszer | Használja mikor |
| --- | --- |
| `db` | Az MRBS kezelje a saját felhasználóit és jelszavait |
| `db_ext` | A felhasználók egy másik SQL adatbázisban vannak tárolva |
| `ldap` | A szervezet rendelkezik LDAP vagy Active Directory-val |
| `imap`, `imap_php`, `pop3` | A levelezőszerver ellenőrzi a hitelesítő adatokat |
| `cas` | A szervezet CAS egyszeri bejelentkezési szolgáltatást használ |
| `saml` | A SAML identitásszolgáltató elérhető a SimpleSAMLphp-n keresztül |
| `joomla`, `wordpress`, `wix` | MRBS meglévő webhely-identitást kell használnia |
| `config` | Egy kicsi, helyileg konfigurált felhasználói lista elegendő |
| `ext` | Egy megbízható külső program végez ellenőrzést |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Nincs szükség hitelesítő adatok ellenőrzésére |

A `config` módszer már nem tartalmaz mintafiókokat. Adja meg saját felhasználóit a `config.inc.php` fájl `$auth['user']` beállításában.

A [POP3](external.md#pop3) USER/PASS hitelesítés alapértelmezés szerint titkosított kapcsolatot igényel.

!!! warning

    Ne csak azért válasszon hitelesítési módot, mert könnyű bekapcsolni. Vegye figyelembe a jelszavak kezelését, a fiókok életciklusát, az átvitel biztonságát, a rendszergazdák leképezését és a helyreállítási eljárásokat.

## Döntési útmutató

- Önálló telepítés esetén kezdje a következővel: [adatbázis hitelesítés](database.md).
- Felügyelt szervezeti címtárhoz használja az [LDAP-hitelesítést](ldap.md).
- A létrehozott egyszeri bejelentkezésről lásd: [külső identitásszolgáltatók](external.md).
- Kerülje a `config` jelet nagyméretű vagy internetkapcsolatos telepítéseknél.
- Csak akkor használja a `none` módot, ha a foglalási műveletek szándékosan nincsenek korlátozva, és más vezérlők megfelelő védelmet biztosítanak.

## Tesztelje a közzététel előtt

Ellenőrizze a sikeres és sikertelen bejelentkezést, kijelentkezést, a munkamenet lejártát, a letiltott fiókokat, a rendszergazdai leképezést és a viselkedést, ha az identitásszolgáltató nem érhető el.

Tartson dokumentált helyreállítási útvonalat, hogy az identitásszolgáltató konfigurációs hibája ne zárjon ki véglegesen minden rendszergazdát.
