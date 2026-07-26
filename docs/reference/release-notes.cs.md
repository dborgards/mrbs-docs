# Poznámky k vydání MRBS 1.12.2

MRBS 1.12.2 byla vydána 26. května 2026. Tato příručka je napsána pro tuto verzi.

## Zabezpečení

Vydání zahrnuje:

- prevence otevřených přesměrování;
- opravy potenciálních otevřených přesměrování v několika cestách;
- oprava otevřeného přesměrování v režimu kiosku, sledovaná jako CVE-2026-46688; a
- oprava padělání požadavku na straně serveru související s importem, sledovaná jako CVE-2026-46382.

## Kompatibilita a údržba

Mezi významné změny patří:

- PHP 8.5 opravy kompatibility;
- vylepšená detekce chybějících PDO ovladačů;
- doporučení pro rozšíření `intl` a `mbstring`;
- aktualizace PHPMailer;
- vylepšení práce s místním prostředím a jazykem; a
- aktualizované údaje adresy URL časového pásma.

## Funkční vylepšení

Vydání přidává nebo zlepšuje:

- komponenty iCalendar;
- import a export vlastních polí;
- výchozí hodnoty pro vlastní pole nové položky;
- třídění uživatelů bez ohledu na velikost písmen;
- zpracování rezervačních zásad pro administrátory; a
- chování kiosku ve vícemístných instalacích.

Pro úplnou historii změn si přečtěte soubor `NEWS` dodávaný s MRBS 1.12.2.

!!! note

    Poznámky k verzi shrnují změny; nejsou náhradou za [postup upgradu](../operations/upgrading.md) ani revizí místní konfigurace.