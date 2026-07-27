# Gyakran ismételt kérdések

Ez a GYIK a nyílt és zárt MRBS támogatási problémákból származó visszatérő kérdéseket tömöríti. A válaszok A MRBS 1.12.2; egy régi megoldás csak azért nem szerepel, mert egyszer megjelent egy kiadásban.

## Hogyan választották ki ezt a GYIK-et

A felülvizsgálat a következő címkék közül legalább egyet tartalmazó problémákra terjedt ki: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, és `custom view help`.

2026. július 26-án csak a `support request` címke 3076 problémát tartalmazott: 1590 nyitott és 1486 lezárt. Sok esetben importált történelmi esetek, egyszeri testreszabások, funkciókra vonatkozó kérések vagy megerősített válasz nélküli kérdések. Az alábbiakban csak az 1.12.2-es verzióhoz még hasznos válaszokkal rendelkező visszatérő kérdések szerepelnek. A probléma hivatkozásai a származást adják meg, nem helyettesítik a jelenlegi konfigurációs hivatkozást.

## Telepítés és diagnosztika

### Miért látok üres oldalt vagy HTTP 500-at?

Először olvassa el a webszervert és a PHP hibanaplókat. Az üres oldal csak a látható tünet; a hasznos hiba általában egy naplóban található. Ezután ellenőrizze:

1. a támogatott PHP verzió és a szükséges bővítmények;
2. `config.inc.php` és `php -l config.inc.php`;
3. adatbázis-kapcsolat és a megfelelő PDO illesztőprogram;
4. fájlengedélyek és az aktív PHP konfiguráció; és
5. hogy a sikertelen kérés eléri-e a tervezett MRBS telepítést.

Ne engedélyezze a nyilvános PHP hibaüzenetet éles rendszeren, és ne illesszen be hitelesítő adatokat a problémába. Lásd: [Hibaelhárítás](../operations/troubleshooting.md). Az eredeti [támogatási eset #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) nem tartalmazott megerősített termékspecifikus javítást, ezért ez a válasz a helyi naplókból származó bizonyítékokkal kezdődik.

### Miért sikertelen az adatbázis-bejelentkezés a cPanel vagy a megosztott tárhelyen?

Használja a tárhely vezérlőpultja által létrehozott pontos adatbázist és felhasználónevet. A cPanel gyakran mindkettő előtagjaként szerepel a tárhelyfiók nevével. Ellenőrizze azt is, hogy a felhasználó jogosult-e az adatbázishoz. A `SQLSTATE[28000]` vagy a „Felhasználó hozzáférése megtagadva” egy adatbázis-hitelesítési vagy engedélyezési hiba, nem pedig egy MRBS táblázathiba.

A `$db_database`, `$db_login` és `$db_password` legyen összhangban a vezérlőpult értékeivel. A sémát csak a csatlakozás sikeressége után hozza létre. Lásd: [3801. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) és [Telepítés](../getting-started/installation.md).

### Miért nincs hatása a konfiguráció módosításának?

Ellenőrizze, hogy szerkesztette-e a telepítés és a webhely által betöltött `config.inc.php`-t. A később hozzárendelt értékek felülírják a korábbiakat. A meglévő területekre mentett beállítások az adatbázisban élnek; A `areadefaults.inc.php` módosítása csak az új területek alapértelmezett beállításait módosítja. Több webhely módban erősítse meg a kiválasztott webhelyet és annak konfigurációját. Végül törölje vagy indítsa újra a PHP műveleti kód gyorsítótárat, ahol lehetséges.

Lásd: [config.inc.php részletességgel](../admin-guide/config-file.md) és [Hibaelhárítás](../operations/troubleshooting.md).

## Bejelentkezés és LDAP

### Hogyan kérhetem meg a felhasználóktól, hogy jelentkezzenek be, mielőtt látnák a naptárat?

Beállítás:

```php
$auth['deny_public_access'] = true;
```

Tesztelje a kijelentkezett nézetet egy privát böngészőablakban. Ez a beállítás blokkolja a nyilvános naptárhoz való hozzáférést; nem választja ki és nem konfigurálja a hitelesítési háttérrendszert. Lásd: [3979. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) és [Felhasználók és engedélyek](../admin-guide/users-and-permissions.md).

### Miért mondja a MRBS, hogy a PHP LDAP kiterjesztés hiányzik?

Telepítse vagy engedélyezze az LDAP kiterjesztést a webszerver által használt PHP futási környezethez, majd indítsa újra azt a futásidőt. A PHP parancssor és a PHP webszerver különböző `php.ini` fájlokat tölthet be, ezért ellenőrizze a webes futásidőt, ne csak a `php -m`-re hagyatkozzon. A csomag pontos neve és az újraindítási parancs az operációs rendszertől és a PHP telepítéstől függ.

Lásd: [1022. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) és [LDAP hitelesítés](../authentication/ldap.md).

### Hogyan találhatom meg a megfelelő LDAP alap DN-t és felhasználói DN-t?

Ne következtessen a címtárfára a szervezet nevéből. Kérdezze le egy LDAP ügyféllel, például `ldapsearch`, ugyanazt a szervert, TLS módot, alap DN-t, keresési azonosítót és felhasználónév attribútumot használva, amelyet a MRBS fog használni. Az Active Directory általában a következőt használja: `sAMAccountName`; Az OpenLDAP általában a `uid` kódot használja, de a címtárséma a mérvadó.

Tesztelje a keresési identitást a végfelhasználói kötéstől elkülönítve, és soha ne tegye közzé a kötési jelszavakat. A [1083. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083) fő oka egy rossz DN volt.

### Hogyan korlátozható a LDAP hozzáférés egy csoportra?

A `$ldap_filter` segítségével eldöntheti, hogy mely címtárfelhasználók férhetnek hozzá a MRBS címhez. Olyan Active Directory-elrendezés esetén, ahol a tagságot a felhasználói objektum tárolja, a szűrő megfelelhet a `memberof`-nek. OpenLDAP-stílusú elrendezés esetén, ahol a tagságot csoportobjektumok tárolják, konfigurálja a `$ldap_filter_base_dn`, `$ldap_filter_user_attr` és egy megfelelő `$ldap_filter` paramétert.

Használja a címtárból a pontos megkülönböztetés- és attribútumneveket, teszteljen egy engedélyezett és egy elutasított fiókot, és ellenőrizze, hogyan viselkednek a beágyazott csoportok. Ezek a hozzáférési szűrők elkülönülnek a `$ldap_admin_group_dn` szűrőtől, amely a MRBS rendszergazdákat azonosítja. Lásd: [2033. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) és [LDAP hitelesítés](../authentication/ldap.md).

### LDAP bejelentkezés működik; miért nem MRBS rendszergazda a felhasználó?

Ha a `$ldap_admin_group_dn` be van állítva, a MRBS ezt a csoportot használja a `$auth['admin']` helyett. Erősítse meg:

- a teljes csoport DN;
- `$ldap_group_member_attrib` — `memberof` alapértelmezés szerint;
- hogy a LDAP keresési azonosság beolvassa a felhasználó tagsági attribútumait; és
- hogy a címtár közvetlen vagy beágyazott tagságot ad-e vissza.

Átmenetileg engedélyezze a LDAP diagnosztikát csak védett tesztkörnyezetben, majd távolítsa el őket. A [3943. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943)-ben a keresési identitás kezdetben nem tudta beolvasni a szükséges csoportinformációkat.

### Miért hibásodhat meg a LDAP a MRBS frissítés után, bár működik a jelszó-kötés?

Előfordulhat, hogy az aktuális MRBS-nek meg kell keresnie a felhasználó DN-jét és attribútumait, például a megjelenített nevet vagy az e-mail címet. Ha az anonim keresés nem érhető el, állítsa be:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Csak azokat az olvasási engedélyeket adja meg a keresési identitásnak, amelyekre szüksége van. A jelszavát tartsa a dokumentum gyökérkönyvtárán kívül, és adja meg egy védett konfigurációs fájlból. Lásd: [3895. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### Kereshet a MRBS egynél több LDAP könyvtárban?

Igen. Számos LDAP beállítás, köztük a `$ldap_host`, `$ldap_port`, `$ldap_base_dn` és keresési attribútumok, tömb is lehet. Ha egy tömbképes LDAP paraméter egy tömb, akkor minden tömbképes paraméternek ugyanannyi elemet kell tartalmaznia, könyvtáronként egyet.

Tesztelje a bejelentkezést, az attribútumkeresést, a hozzáférési szűrőket és az adminisztrátori leképezést minden egyes könyvtárhoz. Lásd: [3981. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) és LDAP részt a `systemdefaults.inc.php` dokumentumban.

## Foglalások, szobák és engedélyek

### Miért működik az egyéni foglalási mező egy foglalásnál, de miért nem egy sorozatnál?

Minden egyéni foglalási oszlopnak léteznie kell mind a `entry`, mind az `repeat` táblázatban, ugyanazzal a névvel, típussal, hosszúsággal, érvényteleníthetőséggel és alapértelmezett értékkel. Mindkét oszlopot egy sémamódosításként kezelje.

Lásd: [3986. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) és [Egyéni mezők](../admin-guide/custom-fields.md).

### A terem kapacitása megakadályozza a túl sok résztvevővel történő foglalást?

Nem. A `capacity` szoba értéke a MRBS által megjelenített szoba metaadata; nem hasonlítják össze automatikusan a foglalás résztvevőinek számával. Ha egy webhelynek érvényesítenie kell ezt a szabályt, adjon hozzá egy azonos résztvevőszámú egyéni mezőt a `entry` és `repeat` mezőhöz, majd hajtsa végre és tartsa fenn a szerveroldali érvényesítést. Az ügyféloldali érvényesítés önmagában nem elegendő.

Ha a regisztráció engedélyezve van, az esemény kapacitása szabályozza az adott esemény regisztrációját; nem választ automatikusan megfelelő méretű helyiséget. Lásd: [1055. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Területek és szobák](../admin-guide/areas-and-rooms.md) és [Egyéni mezők](../admin-guide/custom-fields.md).

### Használhat-e egy terület a 30 perces időközöket reggel és a 15 perceseket később?

Nem szabványos területkonfiguráción keresztül. Egy területnek egyszeri felbontása van. Használja a legkisebb szükséges felbontást az egész napra, vagy hozzon létre külön területeket, ha az erőforrások és a működési modell ezt lehetővé teszi. Az időfüggő felbontás folyamatos kód-testreszabást igényel.

Lásd: [4011. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Miért nem látja a foglalás készítője a Szerkesztés vagy a Törlés lehetőséget?

Tekintse meg a meglévő terület foglalási szabályzatát a **Tárgyalók** címen. Az előzetes/jövőbeni szerkesztési korlátok és a korábbi foglalásokra vonatkozó szabályok még az alkotótól is eltávolíthatják ezeket a műveleteket. Ezenkívül erősítse meg a bejelentkezett személyazonosságot, a tulajdonjogot, a rendszergazdai állapotot, valamint azt, hogy az elem egy előfordulás vagy sorozat.

A `areadefaults.inc.php` módosítása nem frissít egy meglévő területet. Lásd: [3994. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) és [Foglalási szabályzat](../admin-guide/booking-policies.md).

### A többszobás foglalásban kiválasztott szobák tartósan össze vannak kapcsolva?

Az MRBS szám külön foglalási bejegyzéseket hoz létre. Ha az egyiket később szerkesztik vagy törlik, a többi nem egy tartós kapcsolt csoport. Ne másolja be az összes kiválasztott szoba generált listáját minden leírásba, kivéve, ha a webhely ezt a listát is karbantartja a létrehozási, szerkesztési és törlési műveletek során.

Lásd: [2223. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Hozzáadhatok több hozzáférési szintet, vagy csak egy egyéni szerepkörnek adhatok hozzáférést a jelentésekhez?

A MRBS szabvány 0, 1 és 2 hozzáférési szintet használ. A további numerikus szerepkörök és oldalspecifikus engedélyek helyi jogosultság-testreszabást, teszteket és felülvizsgálatot igényelnek minden frissítés után. A régi kiadásból származó javítás nem támogatott konfigurációs lehetőség.

Előnyben részesítse a szabványos terület/helyiség delegálását és a szűk engedélyezési listákkal rendelkező nyilvános jelentéseket, ahol megfelelnek a követelményeknek. Lásd: [3999. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) és [Felhasználók és engedélyek](../admin-guide/users-and-permissions.md).

## E-mail, nyelv és idő

### Miért jelzi az e-mail hibakeresés „Nincs címzett”?

Engedélyezzen legalább egy címzett szerepkört:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Az első opcióhoz állítsa be a `$mail_settings['recipients']` értéket. A terület- és szobaadminisztrátorok e-mail-címét a MRBS címen tárolják. LDAP A felhasználóknak egy olvasható és megfelelően leképezett e-mail attribútumra van szükségük, amikor a foglalót értesítik. Ezután külön tesztelje az események létrehozását, szerkesztését és törlését.

Lásd: [3795. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) és [E-mail értesítések](../admin-guide/email.md).

### Melyik értéket használjam a `$override_locale` esetén?

Használjon BCP 47 nyelvi címkét, például `en`, `en-GB`, `de`, `fr` vagy `es`, ne pedig operációs rendszer területi beállításait. A szervernek továbbra is rendelkeznie kell megfelelő területi adatokkal. Unix-szerű rendszereken a `locale -a` mutatja a telepített területi beállításokat.

Hagyja üresen a `$override_locale` mezőt a MRBS automatikus kiválasztás használatához. Lásd: [3984. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) és [Szöveg és fordítások](../admin-guide/text-and-translations.md).

### Miért pont egy órás idő jelenik meg rosszul?

Ellenőrzés, sorrendben:

1. a szoba és a terület időzónája;
2. a globális `$timezone`;
3. PHP időzónája és időzóna-adatcsomagja;
4. az érintett dátum nyári időszámítási átállása; és
5. hogy a tárolt időbélyeg vagy csak a megjelenítése hibás-e.

Használjon IANA időzónát, például `Europe/Berlin`, ne rögzített UTC-eltolást. A régi problémák verzióspecifikus formázási megoldásokat említenek; A `$force_strftime` nem egy beállítás a MRBS 1.12.2-ben, és nem másolható a [3967. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967) mappából. Lásd: [Hibaelhárítás](../operations/troubleshooting.md).

### Hogyan szabhatom testre vagy fordíthatom le a Súgó oldalt és a felület szövegét?

Az alkalmazáson belüli súgóoldal a `web/site_faq/` címről töltődik be. Például a spanyol a következőt használja: `site_faq_es.html`; állítsa be a `$faqfilelang = 'es'` értéket, amikor a nyelvet kifejezetten ki kell választani. Tartson meg egy teljes lefordított fájlt minden támogatott nyelvhez.

A kezelőfelület rövid módosításához használja az `$vocab_override[LANG][TOKEN]`-t a `config.inc.php`-ban a `web/lang/lang.*` szerkesztése helyett. Az egyéni adatbázismezők tokeneket használnak, például `entry.catering`.

Lásd: [2432. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) és [Szöveg és fordítások](../admin-guide/text-and-translations.md).

## Jelentések, több webhely és testreszabás

### Hogyan exportálhat egy ütemezett feladat jelentést vagy iCalendar-adatokat?

A nem hitelesített GET jelentések alapértelmezés szerint le vannak tiltva. Ha az információ így nyilvánosságra kerülhet, szándékosan engedélyezze, és korlátozza az alábbiakkal:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Használjon kitalálhatatlan kulcsot, szűk terület/helyiség engedélyezési listát, HTTPS és védett ütemezőt. Tesztelje a pontos kimenetet kijelentkezve. A jelentés URL-je tulajdonképpen hitelesítő adat, és kiszivároghat a naplókon vagy az előzményeken.

Lásd: [3742. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) és [Keresés és jelentések](../user-guide/search-and-reports.md).

### Megoszthat több MRBS webhely egy táblázatkészletet?

Nem, nem, ha a foglalásaikat és a beállításokat külön kell választani. Minden webhelynek saját MRBS táblára van szüksége, akár külön adatbázisban, akár egyedi `$db_tbl_prefix` táblával egy megosztott adatbázisban. A kód megosztható, de a táblázatkészletek nem fedhetik át egymást.

Hozzon létre minden webhely tábláit a MRBS sémaszkriptekkel, és alkalmazza következetesen az előtagot. Lásd: [3917. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) és [Több webhely](../operations/multisite.md).

### Minden kért nézet vagy téma elérhető a konfiguráción keresztül?

Nem. Az olyan kérések, mint például további szobaszöveg beillesztése egy adott naptár-elrendezésbe, egyébként független foglalások összekapcsolása, hozzáférési szintek hozzáadása vagy a téma architektúra cseréje, kódmódosítást igényelhet. Támogatási probléma miatti javítás alkalmazása előtt:

- ellenőrizze, hogy az 1.12.2 rendelkezik-e már beállítási vagy bővítési ponttal;
- tartsa a változást a generált és szállítói fájlokon kívül;
- tesztek hozzáadása a létrehozáshoz, szerkesztéshez, törléshez, adatvédelemhez és engedélyekhez; és
- rögzítse a testreszabást a következő frissítéshez.

Ilyen például a [egyéni nézet, 2223. szám](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) és a [témakérés #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).