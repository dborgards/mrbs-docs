# Frissítés

Tervezze meg az MRBS frissítést alkalmazás- és adatbázismódosításként.

## A frissítés előtt

1. Olvassa el a kiadási megjegyzéseket minden átlépő verzióhoz.
2. Készítsen biztonsági másolatot az adatbázisról, és ellenőrizze, hogy visszaállítható-e.
3. Biztonsági mentés `config.inc.php`, egyéni témák, webhely GYIK fájljai és egyéb helyi módosítások.
4. Rögzítse az aktuális PHP-t, az adatbázist, a hitelesítést és a levelezési konfigurációt.
5. Ütemezzen be egy karbantartási időszakot a gyártórendszerekhez.

!!! warning

    Ne írja felül a telepítést, és feltételezze, hogy a helyi változtatások fennmaradnak. Hasonlítsa össze konfigurációját az új mintával, és alkalmazza újra a szándékos felülbírálásokat.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 kiadási megjegyzések](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sütialapú munkamenetek](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Ha a `$auth['session_cookie']['secret']` hiányzik, üres vagy még a régi alapértéket tartalmazza, az MRBS véletlenszerű aláírókulcsot hoz létre és az adatbázisba menti. A felhasználóknak újra be kell jelentkezniük.
- Az `$auth['session_cookie']['include_ip']` beállítás most már működik. Az alapértelmezett `true` értéknél az IP-cím változása után újra be kell jelentkezni. Csak akkor válassza a `false` értéket, ha a gyakori címváltás akadályozza a hozzáférést.

## 1.14.0 → 1.14.1 {#calendar-url}

**Naptár importálása URL-ről**

A végleges HTTP- vagy HTTPS-URL-t adja meg. A gépnév csak nyilvános IP-címekre mutathat, és a webkiszolgálónak közvetlenül el kell érnie a gépet. Az MRBS nem követi az átirányításokat.

Az intraneten vagy privát címen lévő naptárt töltse le, majd importálja fájlként.

## 1.13.x → 1.14.0

- Távolítsa el a `checklang.php` régi példányait a webkönyvtárból. Futtassa a [`check_language.php`](../admin-guide/text-and-translations.md) fájlt egy tesztpéldányon. Csak az `$auth['check_language_users']` listában szereplő rendszergazdák férhetnek hozzá.
- A [`config`](../authentication/index.md) módszer már nem tartalmaz mintafiókokat. Adja meg saját felhasználóit a `config.inc.php` fájl `$auth['user']` beállításában.
- A jelszavas [LDAP](../authentication/ldap.md)-hitelesítés alapértelmezés szerint LDAPS vagy StartTLS használatát igényli. Sikertelen StartTLS esetén a rendszer mindig elutasítja a kapcsolatot.
- A [POP3](../authentication/external.md#pop3) USER/PASS hitelesítés alapértelmezés szerint titkosított kapcsolatot igényel.
- A hitelesített [SMTP](../admin-guide/email.md) alapértelmezés szerint TLS-t igényel. Ha a `$smtp_settings['secure']` értéke üres, a rendszer STARTTLS-t használ.

!!! warning

    Hagyja kikapcsolva ezeket a kivételeket. Bekapcsolásukkal a jelszavak láthatóvá válhatnak a hálózaton.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

A `db` használatakor a jelszó visszaállításához az `$url_base` értéke a teljes nyilvános URL legyen protokollal, gépnévvel és útvonallal. Máskülönben a hivatkozás eltűnik, és a kérés a bejelentkezéshez irányít.

```php
$url_base = "https://example.org/mrbs";
```

- Az `ext` és `nw` esetén a szóközt tartalmazó argumentumokat tömbben adja meg. A szöveg idézőjelek között is a térközöknél válik szét.
- A CSV-export aposztrófot tesz a következő karakterekkel kezdődő szövegek elé: `=`, `+`, `-`, `@`, `TAB`, `CR`. A számok változatlanok.
- Távolítsa el a `$clipped` beállítást. A havi nézet továbbra is a `$clipped_month` beállítást használja.

[Külső program](../authentication/external.md) · [Keresés és jelentések](../user-guide/search-and-reports.md)

## Cserélje ki az alkalmazásfájlokat

A `web/` tartalmát új könyvtárba telepítse. A régi felülírásakor elavult fájlok maradhatnak meg.

Különösen:

- kezdje az új `config.inc.php-sample`-től;
- a szükséges értékek átvitele a régi `config.inc.php`-ből;
- az egyéni témák és a GYIK tartalmak tudatos alkalmazása újra; és
- ne cserélje le az új alapértelmezett fájlokat régi másolatokra.

## Adatbázis frissítés

A szabványos séma verziója továbbra is 82. Ne futtassa újra a telepítőszkripteket.

Az MRBS automatikusan frissíti a támogatott előzménysémákat az alkalmazás első futtatásakor. Kérhet adatbázis hitelesítő adatokat a táblák módosításának jogával.

Használjon dedikált frissítési fiókot, ha a normál futásidejű fiók nem tudja megváltoztatni a sémát.

## Ellenőrzés

Ellenőrizze a visszaállító hivatkozás gépnevét és útvonalát. Foglalja le ugyanazt a termet azonos időpontra két munkamenetben egyszerre. Csak az egyik foglalás sikerülhet.

Frissítés után tesztelje:

- be- és kijelentkezés;
- rendszergazdai hozzáférés;
- napi, heti és havi nézet;
- létrehozása, szerkesztése és törlése;
- ismétlődő foglalások;
- jóváhagyás és regisztráció, ahol engedélyezve van;
- keresés, jelentések és exportálás;
- e-mail kézbesítés; és
- háttér vagy integrációs útvonalak, például LDAP, SAML vagy CMS bejelentkezés.

Tekintse meg a rendszergazda **Súgó** oldalon a várható MRBS és sémaverziókat.

## Visszagörgetés

A visszaállításhoz a korábbi alkalmazásfájlokra és egy kompatibilis adatbázis biztonsági másolatra is szükség van. Ha csak a fájlokat állítja vissza, előfordulhat, hogy a régi alkalmazás egy újabb sémához csatlakozik.