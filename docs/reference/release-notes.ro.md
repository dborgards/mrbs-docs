# Note de lansare pentru MRBS 1.12.2

MRBS 1.12.2 a fost lansat pe 26 mai 2026. Acest manual este scris pentru acea versiune.

## Securitate

Lansarea include:

- prevenirea redirecționărilor deschise;
- remedieri pentru potențialele redirecționări deschise în mai multe căi;
- o redirecționare deschisă în modul chioșc, urmărită ca CVE-2026-46688; şi
- o remediere de falsificare a cererilor de pe server legate de import, urmărită ca CVE-2026-46382.

## Compatibilitate și întreținere

Modificările notabile includ:

- PHP 8.5 corecții de compatibilitate;
- detectarea îmbunătățită a driverelor PDO lipsă;
- recomandări pentru extensiile `intl` și `mbstring`;
- Actualizări PHPMailer;
- Îmbunătățiri de gestionare a localizării și a limbii; şi
- datele URL actualizate ale fusului orar.

## Îmbunătățiri funcționale

Versiunea adaugă sau îmbunătățește:

- componente iCalendar;
- import și export de câmpuri personalizate;
- valorile implicite pentru câmpurile personalizate de intrare nouă;
- sortarea utilizatorilor fără majuscule;
- gestionarea politicilor de rezervare pentru administratori; şi
- comportamentul chioșcului în instalațiile multisite.

Pentru istoricul complet al modificărilor, citiți fișierul `NEWS` livrat cu MRBS 1.12.2.

!!! note

    Notele de lansare rezumă modificările; nu sunt un substitut pentru [procedura de actualizare](../operations/upgrading.md) sau o revizuire a configurației locale.
