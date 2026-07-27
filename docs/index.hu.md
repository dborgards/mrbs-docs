---
hide:
  - navigation
  - toc
---

# Tárgyalótermek foglalása, papírmunka nélkül

Az MRBS egy ingyenes, webalapú alkalmazás tárgyalók és egyéb megosztott erőforrások lefoglalására. Ez a kézikönyv a következőre vonatkozik: **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Telepítés MRBS**

    ---

    Készítse elő a PHP-t és egy adatbázist, telepítse az alkalmazást, és fejezze be a kezdeti beállítást.

    [:octicons-arrow-right-24: Kezdje el](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **A naptár használata**

    ---

    Találjon egy szobát, hozzon létre foglalásokat, és kezelje az ismétlődő megbeszéléseket.

    [:octicons-arrow-right-24: Használati útmutató](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Futtassa a telepítést**

    ---

    Konfigurálja a területeket, szobákat, felhasználókat, hitelesítést, e-maileket és foglalási szabályzatot.

    [:octicons-arrow-right-24: Rendszergazdai útmutató](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Biztonságos működés**

    ---

    Tervezze meg a frissítéseket, biztosítsa a telepítést, hárítsa el a problémákat és karbantartsa az adatbázist.

    [:octicons-arrow-right-24: Műveleti útmutató](operations/security.md)

</div>

## Válassza ki az utat

=== "Új telepítés"

    1. Ellenőrizze a [követelményeket](getting-started/requirements.md).
    2. Kövesse a következőt: [telepítési útmutató](getting-started/installation.md).
    3. Végezze el az [első beállítást](getting-started/first-setup.md).

=== "Meglévő telepítés"

    1. Olvassa el a [frissítési útmutatót](operations/upgrading.md).
    2. Készítsen biztonsági másolatot az adatbázisról és a konfigurációról.
    3. Tekintse át az [1.12.2 kiadási megjegyzéseit](reference/release-notes.md).

=== "Valamit konfigurálni kell"

    Kezdje a [konfiguráció áttekintése](admin-guide/configuration.md) jellel, majd a [konfigurációs hivatkozás](reference/configuration.md) segítségével keresse meg a megfelelő beállítást.

!!! info "Kiadás-specifikus dokumentáció"

    Ez a kézikönyv az MRBS 1.12.2. A beállítások és a viselkedés a fejlesztési ágban vagy a régebbi kiadásokban eltérhetnek.

## Mit kínál az MRBS

- Napi, heti, havi és éves naptárnézet
- Rugalmas, ismétlődő foglalás
- Konfliktusmegelőzés és konfigurálható foglalási szabályzat
- MySQL és PostgreSQL támogatás
- Több hitelesítési háttér és hozzáférési szint
- E-mail értesítések, jelentések és naptárexportálás
- Több nyelv és területenkénti konfiguráció

Az MRBS a GNU General Public License alatt kerül terjesztésre. A forráskód, a letöltések és a problémakövetés a következő címen érhető el: [MRBS projekt a GitHubon](https://github.com/meeting-room-booking-system/mrbs-code).
