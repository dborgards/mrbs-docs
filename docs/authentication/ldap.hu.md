# LDAP hitelesítés

A LDAP hitelesítés ellenőrzi a MRBS felhasználókat egy LDAP címtárhoz, például OpenLDAP vagy Microsoft Active Directoryhoz.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

A PHP LDAP bővítményt telepíteni kell.

## Csatlakozási beállítások

Konfigurálja a címtárszervereket, a protokoll verzióját, a szállítási biztonságot, az alap megkülönböztető nevet és a keresési szűrőket a `config.inc.php` helyen. Másolja át a megfelelő LDAP beállításokat a `systemdefaults.inc.php` mappából, mielőtt módosítaná azokat.

Titkosított átvitel előnyben részesítése:

- LDAPS, ahol támogatott; vagy
- LDAP StartTLS-szel.

Telepítse és ellenőrizze a címtárkiszolgáló tanúsítványláncát. Ne tiltsa le az ellenőrzést a tanúsítványprobléma megkerülése érdekében.

## Felhasználói keresés

A bejelentkezési név a konfigurált felhasználói attribútum és szűrő használatával található. A címtárelrendezések eltérőek, ezért tesztelje a következőket:

- normál felhasználó;
- rendszergazda;
- az engedélyezett szervezeti egységen kívüli felhasználó;
- letiltott fiók; és
- adott esetben érvényes, nem ASCII karaktereket tartalmazó felhasználónév.

## Csoportok és rendszergazdák

A MRBS címtárattribútumokat és csoporttagságot használhat a felhasználók azonosítására vagy leírására. Győződjön meg arról, hogy a beágyazott csoport viselkedése megegyezik a címtárával, és dokumentálja, hogy mely csoportok biztosítják a MRBS adminisztrációt.

## Attribútumleképezés

Az opcionális leképezések lekérhetik az e-mail címeket és megjelenített neveket:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Az attribútumnevek és a visszaadott formátumok az LDAP megvalósítások között változnak.

## Biztonságos hibaelhárítás

LDAP a hibakeresési opciók felfedhetik a könyvtár részleteit. Csak korlátozott tesztre engedélyezze őket, korlátozza a kimenethez való hozzáférést, majd azonnal tiltsa le őket.

Ha a bejelentkezés sikertelen, ellenőrizze a szállítást és a tanúsítványokat, mielőtt megváltoztatná a keresési szűrőket vagy a hitelesítő adatokat.