# MRBS 1.14.2 kiadási megjegyzések

[Frissítés](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sütialapú munkamenetek](../operations/upgrading.md#cookie-upgrade) · Az MRBS figyelmen kívül hagyja a régi, közismert aláírókulcsot, és alapértelmezés szerint az ügyfél IP-címéhez köti a sütialapú munkameneteket.
- Minden sütialapú munkamenet megőrzi a saját lejárati idejét. A mentés már nem ad új sorokat a `variables` táblához.
- [Multisite](../operations/multisite.md) · A `site` értékeként egyetlen könyvtárnevet adjon meg. A `.` és `..` értékekre, illetve a `/`, `\` jelet vagy nullbájtot tartalmazó nevekre az MRBS HTTP 403 választ ad.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Az MRBS alapértelmezés szerint kitakarja a hibanapló GET- és POST-adataiban a felhasználóneveket, jelszavakat, valamint a jelszó-visszaállítási és jelentéskulcsokat.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Naptár importálása URL-ről](../operations/upgrading.md#calendar-url) · A végleges HTTP- vagy HTTPS-URL-t adja meg. A gépnév csak nyilvános IP-címekre mutathat, és a webkiszolgálónak közvetlenül el kell érnie a gépet. Az MRBS nem követi az átirányításokat.
- Az MRBS megakadályozza, hogy módosított bejelentkezési hivatkozások más webhelyekre irányítsák a felhasználókat.
- A felhasználói fiókok kezelői nem módosíthatnak a sajátjuknál magasabb hozzáférési szintű fiókokat.
- Az MRBS az adatok e-mailes elküldése előtt ellenőrzi az eredeti foglalás módosítására vonatkozó jogosultságot. A módosítás visszavonásakor törli a várakozó értesítéseket.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Az új területekre, termekre és az események számára vonatkozó importüzenetek már MessageFormatter formátumúak. Az ICU aposztrófszintaxisa `intl` nélkül is működik.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- A kiadás javítja a naptárimportálás üzeneteiben és a DataTables nyomtatási nézetében előforduló XSS-hibákat.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- A [`config`](../authentication/index.md) módszer már nem tartalmaz mintafiókokat. Adja meg saját felhasználóit a `config.inc.php` fájl `$auth['user']` beállításában.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- A jelszavas [LDAP](../authentication/ldap.md)-hitelesítés alapértelmezés szerint LDAPS vagy StartTLS használatát igényli. Sikertelen StartTLS esetén a rendszer mindig elutasítja a kapcsolatot.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- A [POP3](../authentication/external.md#pop3) USER/PASS hitelesítés alapértelmezés szerint titkosított kapcsolatot igényel.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- A hitelesített [SMTP](../admin-guide/email.md) alapértelmezés szerint TLS-t igényel. Ha a `$smtp_settings['secure']` értéke üres, a rendszer STARTTLS-t használ.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Távolítsa el a `checklang.php` régi példányait a webkönyvtárból. Futtassa a [`check_language.php`](../admin-guide/text-and-translations.md) fájlt egy tesztpéldányon. Csak az `$auth['check_language_users']` listában szereplő rendszergazdák férhetnek hozzá.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- A foglalási korlátok, a jelentkezők száma és a jelszó-visszaállítás üzenetei mostantól MessageFormatter-mintákat használnak. A `$vocab_override` régi `sprintf` mintái továbbra is működnek, de nevesített értékek esetén figyelmeztetés jelenik meg az elavult szintaxisról.
- Mentse a `$db_login` és `$db_password` értékét a webes gyökérkönyvtáron kívüli fájlba. A [`config.inc.php`](../admin-guide/config-file.md) fájlban abszolút elérési úttal töltse be.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Naptárimportáláskor az MRBS megjelenítés előtt kódolja a fájlneveket az XSS elkerülésére. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Az adatbázis-tranzakció megakadályozza, hogy egyidejű kérések ugyanazt a termet kétszer foglalják le ugyanarra az időre.
- A foglalás típusának módosításakor az űrlap újra ellenőrzi a maximális időtartamot. Az órák és időszakok kivételeit külön állítsa be.
- PostgreSQL alatt ismét átnevezhetők a termek. A terület hibaüzenetei helyesen jelenítik meg a különleges karaktereket. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Az `ext` és `nw` esetén a szóközt tartalmazó argumentumokat tömbben adja meg. A szöveg idézőjelek között is a térközöknél válik szét.
- Távolítsa el a `$clipped` beállítást. A havi nézet továbbra is a `$clipped_month` beállítást használja.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Őrizze meg a formázási helyőrzőket](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- A `db` használatakor a jelszó visszaállításához az `$url_base` értéke a teljes nyilvános URL legyen protokollal, gépnévvel és útvonallal. Máskülönben a hivatkozás eltűnik, és a kérés a bejelentkezéshez irányít. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- A CSV-export aposztrófot tesz a következő karakterekkel kezdődő szövegek elé: `=`, `+`, `-`, `@`, `TAB`, `CR`. A számok változatlanok. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Csak a foglalási adminisztrátorok kérhetnek további adatokat. A felhasználók csak saját foglalásaikról küldhetnek emlékeztetőt. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
