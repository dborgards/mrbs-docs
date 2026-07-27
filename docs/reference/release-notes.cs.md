# Poznámky k vydání MRBS 1.12.2

Verze MRBS 1.12.2 byla vydána 26. května 2026. Tato příručka se vztahuje právě k této verzi.

## Zabezpečení

Vydání zahrnuje:

- ochranu proti otevřenému přesměrování;
- opravy potenciálních otevřených přesměrování v několika cestách;
- oprava otevřeného přesměrování v režimu kiosku, sledovaná jako CVE-2026-46688; a
- opravu padělání požadavků na straně serveru souvisejícího s importem, evidovanou jako CVE-2026-46382.

## Kompatibilita a údržba

Mezi významné změny patří:

- opravy kompatibility s PHP 8.5;
- vylepšená detekce chybějících PDO ovladačů;
- doporučení pro rozšíření `intl` a `mbstring`;
- aktualizace PHPMailer;
- lepší práci s národním prostředím a jazykem;
- aktualizované údaje adresy URL časového pásma.

## Funkční vylepšení

Vydání přidává nebo zlepšuje:

- komponenty iCalendar;
- import a export vlastních polí;
- výchozí hodnoty pro vlastní pole nové položky;
- třídění uživatelů bez ohledu na velikost písmen;
- uplatňování pravidel rezervací na správce;
- chování kiosku ve vícemístných instalacích.

Pro úplnou historii změn si přečtěte soubor `NEWS` dodávaný s MRBS 1.12.2.

!!! note

    Poznámky k verzi změny pouze shrnují; nenahrazují [postup aktualizace](../operations/upgrading.md) ani kontrolu místní konfigurace.
