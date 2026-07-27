# Első beállítás

Hajtsa végre ezeket a lépéseket, mielőtt megnyitná a MRBS számot a normál felhasználók számára.

## Hozza létre az első rendszergazdát

Az alapértelmezett hitelesítési módszer a `db`. Új telepítéskor a MRBS kéri, hogy hozza létre az első rendszergazdai fiókot.

Használjon egyedi fiókot erős jelszóval. Hozzon létre külön, nem rendszergazdai fiókokat a normál foglalásokhoz ahelyett, hogy a rendszergazdai fiókot használná a napi munkához.

Ha másik hitelesítési háttérrendszert választott, a folytatás előtt határozza meg annak rendszergazdai leképezését. Lásd: [Hitelesítés](../authentication/index.md).

## Hozzon létre egy területet

A **terület** olyan szobákat csoportosít, amelyeknek közös a helye, menetrendje vagy foglalási szabályzata. Ilyen például az épület, az iroda, az egyetem vagy a felszerelések gyűjteménye.

1. Jelentkezzen be rendszergazdaként.
2. Nyissa meg a **Tárgyalók** oldalt.
3. Adjon hozzá egy területet.
4. Állítsa be az időzónát, a nyitvatartási időt, az időfelbontást és a foglalási szabályzatot.
5. Mentse a helyet.

Az adatbázisban tárolt területbeállítások erre a területre vonatkoznak. A `areadefaults.inc.php` módosításai vagy az ezzel egyenértékű felülírások csak a később létrehozott területeket érintik.

## Hozzon létre egy szobát

Minden foglalható erőforrás szobaként jelenik meg.

1. Nyissa meg a területet innen: **Tárgyalók**.
2. Adjon hozzá egy szobát.
3. Adjon világos nevet és leírást.
4. Adja meg az elérhetőségeket vagy a rendszergazda címét, ha szükséges.
5. Mentse a tárgyalót.

A helyiségek nem csak fizikai tárgyalótermeket képviselhetnek – például járművek, felszerelések, asztalok vagy oktatási terek.

## Készítsen próbafoglalást

Nyisson meg egy naptárnézetet, válasszon egy szabad idősávot, és hozzon létre egy rövid tesztfoglalást. Ellenőrizze, hogy:

- a foglalás a várt szobában és időzónában jelenik meg;
- egy másik átfedő foglalás elutasításra kerül;
- a készítő szerkesztheti vagy törölheti a foglalást;
- a rendszergazda kezelheti; és
- a konfigurált e-mail címzettek üzenetet kapnak.

Az ellenőrzés befejezése után törölje a tesztfoglalást.

## Tekintse át a telepítést

Rendszergazdaként nyissa meg a **Súgót**, és erősítse meg:

- MRBS 1.12.2-es verziót jelent;
- a várt adatbázisrendszer csatlakoztatva van;
- a tervezett hitelesítési és munkameneti módszerek aktívak;
- a szerveridő és a szoba időzóna helyes; és
- a szükséges PHP bővítmények betöltve.

Ezután tekintse át:

- [Biztonság](../operations/security.md)
- [Felhasználók és engedélyek](../admin-guide/users-and-permissions.md)
- [Foglalási szabályzat](../admin-guide/booking-policies.md)
- [E-mail értesítések](../admin-guide/email.md)