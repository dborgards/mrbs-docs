# Rezervări recurente

Rezervările recurente creează o serie dintr-un singur formular de rezervare. Sunt utile pentru întâlnirile săptămânale ale echipei, recenziile lunare, perioadele de predare și alte evenimente regulate.

## Creați o serie

Când este disponibilă recurența:

1. Creați o rezervare în mod normal.
2. Activați opțiunea de repetare.
3. Alegeți modelul de recurență și intervalul.
4. Setați data de încheiere a seriei.
5. Examinați datele generate și salvați.

Modelele exacte oferite depind de modul de calendar configurat.

## Posturi lunare

MRBS distinge între o zi numerotată a săptămânii și ultima zi a unei luni.

- **A cincea luni** creează o apariție numai în lunile care conțin cinci luni.
- **Lunia trecută** folosește a patra zi de luni când o lună are doar patru.

Aceeași distincție se aplică atunci când se numără înapoi de la sfârșitul lunii.

## Conflicte și limite

Fiecare apariție generată este verificată. O serie poate eșua atunci când:

- una sau mai multe date intră în conflict cu o rezervare existentă;
- un eveniment încalcă o politică de zonă;
- seria depășește numărul maxim configurat de intrări; sau
- data de încheiere solicitată este în afara ferestrei permise de rezervare.

MRBS 1.12.2 este implicit la maximum 366 de intrări generate. Administratorii pot schimba `$max_rep_entrys`, dar ar trebui să păstreze o limită practică pentru a preveni seria mari accidentale.

## Schimbați sau ștergeți o serie

Când editați sau ștergeți o rezervare repetată, MRBS face distincția între o singură apariție și serie.

Utilizați o modificare cu o singură apariție pentru o excepție, cum ar fi o întâlnire mutată. Schimbați seria când programul în sine s-a schimbat.

!!! warning

    Înainte de a șterge sau de a modifica substanțial o serie de lungă durată, verificați dacă aparițiile individuale au fost deja modificate. O acțiune la nivel de serie poate afecta mai multe rezervări decât era prevăzut.