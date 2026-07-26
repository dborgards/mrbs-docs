# Ponavljajoče se rezervacije

Ponavljajoče se rezervacije ustvarijo niz iz enega obrazca za rezervacijo. Uporabni so za tedenske timske sestanke, mesečne preglede, obdobja poučevanja in druge redne dogodke.

## Ustvari serijo

Ko je na voljo ponovitev:

1. Običajno ustvarite rezervacijo.
2. Omogočite možnost ponovitve.
3. Izberite vzorec ponavljanja in interval.
4. Nastavite končni datum serije.
5. Preglejte generirane datume in shranite.

Natančni ponujeni vzorci so odvisni od konfiguriranega koledarskega načina.

## Mesečne pozicije

MRBS razlikuje med oštevilčenim delovnim dnem in zadnjim delovnim dnem v mesecu.

- **Peti ponedeljek** ustvari pojav samo v mesecih, ki vsebujejo pet ponedeljkov.
- **Zadnji ponedeljek** uporablja četrti ponedeljek, ko ima mesec le štiri.

Enako razlikovanje velja pri štetju nazaj od konca meseca.

## Konflikti in omejitve

Vsak ustvarjen pojav se preveri. Serija lahko spodleti, ko:

- eden ali več datumov je v nasprotju z obstoječo rezervacijo;
- dogodek krši območno politiko;
- serija presega konfigurirano največje število vnosov; oz
- zahtevani končni datum je izven dovoljenega roka za rezervacijo.

MRBS 1.12.2 je privzeto največ 366 generiranih vnosov. Skrbniki lahko spremenijo `$max_rep_entrys`, vendar morajo upoštevati praktično omejitev, da preprečijo nenamerne velike serije.

## Spremenite ali izbrišite serijo

Ko urejate ali brišete ponovljeno rezervacijo, MRBS razlikuje med posameznim pojavom in nizom.

Uporabite enkratno spremembo za izjemo, kot je premaknjeno srečanje. Spremenite serijo, ko se spremeni sam urnik.

!!! warning

    Preden izbrišete ali bistveno spremenite dolgotrajno serijo, preverite, ali so bile posamezne pojavitve že spremenjene. Ukrep za celotno serijo lahko vpliva na več rezervacij, kot je bilo predvideno.