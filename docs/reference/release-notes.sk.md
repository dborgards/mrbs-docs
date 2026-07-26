# Poznámky k vydaniu MRBS 1.12.2

MRBS 1.12.2 bola vydaná 26. mája 2026. Táto príručka je napísaná pre toto vydanie.

## Bezpečnosť

Vydanie obsahuje:

- prevencia otvorených presmerovaní;
- opravy pre potenciálne otvorené presmerovania v niekoľkých cestách;
- oprava otvoreného presmerovania v režime kiosku, sledovaná ako CVE-2026-46688; a
- oprava falšovania požiadavky na strane servera súvisiaca s importom, sledovaná ako CVE-2026-46382.

## Kompatibilita a údržba

Medzi významné zmeny patria:

- PHP 8.5 opravy kompatibility;
- vylepšená detekcia chýbajúcich ovládačov PDO;
- odporúčania pre rozšírenia `intl` a `mbstring`;
- aktualizácie PHPMailer;
- vylepšenia miestneho nastavenia a jazyka; a
- aktualizované údaje adresy URL časového pásma.

## Funkčné vylepšenia

Vydanie pridáva alebo zlepšuje:

- komponenty iCalendar;
- import a export vlastných polí;
- predvolené hodnoty pre vlastné polia novej položky;
- triedenie používateľov bez ohľadu na veľkosť písmen;
- spracovanie rezervačných zásad pre administrátorov; a
- správanie kiosku v inštaláciách na viacerých miestach.

Úplnú históriu zmien nájdete v súbore `NEWS` dodávanom s MRBS 1.12.2.

!!! note

    Poznámky k vydaniu sumarizujú zmeny; nie sú náhradou za [postup aktualizácie](../operations/upgrading.md) ani prehľad lokálnej konfigurácie.