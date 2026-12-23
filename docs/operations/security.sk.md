# Bezpečnosť

Bezpečnosť systému závisí od webového servera, PHP, databázy, konfigurácie MRBS a zvoleného poskytovateľa identity.

## Udržujte softvér aktuálny

- **1.14.2** · MRBS ignoruje pôvodný verejne známy podpisový kľúč a predvolene viaže relácie s cookies na IP adresu klienta.
- **1.14.1** · MRBS blokuje presmerovania na iné weby cez upravené prihlasovacie odkazy.
- **1.14.0** · Táto verzia opravuje chyby XSS v správach pri importe kalendára a v náhľade tlače DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Odstráňte z webového adresára staré kópie `checklang.php`.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [Poznámky k vydaniu MRBS 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Udržujte PHP, databázu, webový server a operačný systém v rámci podporovaných životných cyklov dodávateľov.

## Chráňte konfiguráciu a prepravu

- Podávajte MRBS nad HTTPS.
- Obmedziť prístup na `config.inc.php`.
- Udržujte databázu, SMTP, LDAP a poverenia API mimo kontroly zdroja.
- Overte TLS kolegov a názvy hostiteľov.
- Otočte poverenia po podozrení na kontakt.

## Privilégiá databázy

Použite vyhradený databázový účet aplikácie a udeľte mu iba potrebné oprávnenia. Ak je to z prevádzkového hľadiska možné, na zmeny schémy pri aktualizácii použite samostatný účet.

Zálohy obsahujú rezervačné a používateľské údaje a vyžadujú rovnakú ochranu ako produkčná databáza.

## Verejný prístup

Explicitne skontrolujte správanie pri odhlásení:

- viditeľnosť detailov rezervácie;
- súkromné rezervácie;
- vyhľadávanie a verejné správy;
- režim kiosku;
- vývoz kalendára; a
- registračné mená.

Použite `$auth['deny_public_access']`, keď si každý prístup vyžaduje reláciu.

## Inštalačné súbory

Nevystavujte testovacie pomôcky, SQL skripty, zálohy, protokoly ani konfiguračné kópie prostredníctvom webového servera. Súbory ako `testdata.php` sú určené na testovanie a nesmú zostať verejne dostupné.

## Ťažba dreva

Zaznamenajte prevádzkové chyby bez poverení alebo obsahu súkromnej rezervácie. Protokolovanie poverení je predvolene zakázané a malo by zostať vypnuté:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

MRBS predvolene maskuje v denníku chýb používateľské mená, heslá a kľúče na obnovu hesla a pre zostavy v údajoch GET a POST.

## Rutinná kontrola

Pravidelne kontrolujte:

- správcovské účty;
- kontakty na správcu oblasti a miestnosti;
- kľúče verejných správ;
- tajomstvá poskytovateľov identity;
- obnovenie zálohy;
- aktualizácie závislostí a vydaní; a
- webové a aplikačné denníky pre neočakávaný prístup.
