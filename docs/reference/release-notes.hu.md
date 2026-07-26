# MRBS 1.12.2 kiadási megjegyzések

MRBS Az 1.12.2 2026. május 26-án jelent meg. Ez a kézikönyv ehhez a kiadáshoz készült.

## Biztonság

A kiadás tartalmazza:

- nyílt átirányítások megelőzése;
- javítások a lehetséges nyitott átirányításokhoz több útvonalon;
- egy kioszk módú nyílt átirányítási javítás, amely CVE-2026-46688 néven van nyomon követve; és
- egy importtal kapcsolatos szerveroldali kérés-hamisítási javítás, a CVE-2026-46382 jelzéssel.

## Kompatibilitás és karbantartás

A figyelemre méltó változások a következők:

- PHP 8.5-ös kompatibilitási javítások;
- a hiányzó PDO illesztőprogramok jobb észlelése;
- ajánlások a `intl` és `mbstring` kiterjesztéshez;
- PHPMailer frissítések;
- területi és nyelvi kezelési fejlesztések; és
- frissített időzóna URL-adatok.

## Funkcionális fejlesztések

A kiadás hozzáadja vagy javítja:

- iCalendar összetevők;
- egyedi mezők importja és exportja;
- az új bejegyzésű egyéni mezők alapértelmezett értékei;
- kis- és nagybetűk megkülönböztetése;
- foglalási szabályzat kezelése adminisztrátorok számára; és
- kioszk viselkedése több helyszínes telepítéseknél.

A teljes változástörténetért olvassa el a `NEWS` fájlt, amelyet a MRBS 1.12.2.

!!! note

    A kiadási megjegyzések összefoglalják a változásokat; nem helyettesítik a [frissítési eljárás](../operations/upgrading.md) számot vagy a helyi konfiguráció áttekintését.