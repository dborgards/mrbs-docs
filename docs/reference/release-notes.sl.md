# MRBS Opombe ob izdaji 1.12.2

MRBS 1.12.2 je bil izdan 26. maja 2026. Ta priročnik je napisan za to izdajo.

## Varnost

Izdaja vključuje:

- preprečevanje odprtih preusmeritev;
- popravki za morebitne odprte preusmeritve na več poteh;
- popravek odprte preusmeritve v načinu kioska, sleden kot CVE-2026-46688; in
- popravek ponarejanja zahtev na strani strežnika, povezan z uvozom, ki se spremlja kot CVE-2026-46382.

## Združljivost in vzdrževanje

Pomembne spremembe vključujejo:

- PHP 8.5 popravki združljivosti;
- izboljšano zaznavanje manjkajočih gonilnikov PDO;
- priporočila za razširitvi `intl` in `mbstring`;
- Posodobitve PHPMailerja;
- izboljšave obravnave krajev in jezika; in
- posodobljeni podatki URL časovnega pasu.

## Funkcionalne izboljšave

Izdaja doda ali izboljša:

- komponente iCalendar;
- uvoz in izvoz polj po meri;
- privzete vrednosti za polja po meri za nov vnos;
- razvrščanje uporabnikov brez upoštevanja velikih in malih črk;
- vodenje politik rezervacij za skrbnike; in
- obnašanje kioska v namestitvah na več mestih.

Za celotno zgodovino sprememb preberite datoteko `NEWS`, ki je priložena MRBS 1.12.2.

!!! note

    Opombe ob izdaji povzemajo spremembe; niso nadomestilo za [postopek nadgradnje](../operations/upgrading.md) ali pregled lokalne konfiguracije.