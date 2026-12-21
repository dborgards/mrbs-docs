# Oblasti a zdroje

Oblasti a miestnosti tvoria základ každej inštalácie MRBS.

## Naplánujte si hierarchiu

Použite oblasť pre zdroje, ktoré zdieľajú správanie pri plánovaní. Dobré hranice oblasti zahŕňajú:

- budova alebo kampus;
- časové pásmo;
- oddelenie s vlastnými správcami;
- harmonogram alebo časové rozlíšenie; alebo
- spoločné zásady rezervácie a ochrany osobných údajov.

Použite miestnosti pre jednotlivé zdroje, ktoré si ľudia rezervujú.

## Nastavenia oblasti

Správa oblasti riadi nastavenia, ako napríklad:

- časové pásmo;
- plánovanie na základe času alebo období;
- otváracie a zatváracie časy;
- rozlíšenie časového úseku a predvolené trvanie;
- vopred rezervačné a zrušené okná;
- maximálne trvanie rezervácie a limity používania;
- súkromie;
- schválenie, pripomienky a potvrdenie;
- registrácia; a
- predvolený typ rezervácie.

Nastavenia uložené pre existujúcu oblasť sú uložené v databáze.

!!! important

    `areadefaults.inc.php` dodáva predvolené hodnoty pre **nové** oblasti. Jeho zmena neaktualizuje existujúce oblasti. Upravte existujúce oblasti cez **Izby**.

## Nastavenia zdroja

Dajte každej izbe jedinečný, rozpoznateľný názov. Popisy môžu zahŕňať pokyny o kapacite, vybavení, dostupnosti alebo umiestnení.

Kontaktné polia správcu možno použiť na oznamovanie a delegovanú správu. Udržujte adresy aktuálne, najmä keď správcovia oblastí alebo miestností dostávajú správy o rezervácii.

## Režim obdobia

Režim periódy nahrádza časové hodiny pomenovanými časovými úsekmi, ako sú hodiny alebo smeny. Definujte obdobia v konfigurácii pred vytvorením alebo zmenou oblasti, ktorá ich používa.

Zmeny v aktuálnom cestovnom poriadku môžu ovplyvniť spôsob zobrazenia existujúcich rezervácií. Naplánujte a otestujte významné zmeny obdobia pred ich použitím vo výrobe.

## Vlastné polia zdroja

MRBS môže zobraziť ďalšie stĺpce databázy v miestnostiach. Vlastné polia vyžadujú zmenu schémy a konfiguráciu štítkov alebo možností výberu.

Najprv zálohujte databázu a postupujte podľa pravidiel pre vlastné polia v pôvodnom dokumente [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/INSTALL.md) pre MRBS 1.14.0.
