# Paranna tätä käsikirjaa

Käsikirjaa ylläpidetään Markdown-muodossa hakemistossa `docs/`, ja sivusto rakennetaan MkDocsilla.

## Paikallinen esikatselu

Luo virtuaalinen ympäristö ja asenna dokumentaatioriippuvuudet:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Avaa MkDocsin tulostama paikallinen osoite. Esikatselu rakennetaan uudelleen, kun lähdetiedosto muuttuu.

## Vahvista sivusto

Ennen vetopyynnön avaamista:

```console
mkdocs build --strict
```

Tiukka rakennustila ilmoittaa puuttuvista navigointimerkinnöistä, MkDocsin havaitsemista virheellisistä linkeistä ja määritysvaroituksista.

## Kirjoittamisen periaatteet

- Kirjoita tietylle tehtävälle ja yleisölle.
- Ilmoita MRBS-versio, kun toiminta riippuu julkaisusta.
- Suosi testattuja esimerkkejä tyhjentävien luetteloiden sijaan.
- Älä koskaan sisällytä oikeita valtuustietoja tai yksityisiä varaustietoja.
- Linkitä toisiinsa liittyvät tehtävät suurten osien kopioimisen sijaan.
- Päivitä kaikki saatavilla olevat käännökset, kun se on mahdollista.

## Käännökset

Englanti on viiteteksti. Käännetyt sivut käyttävät samaa suhteellista polkua ja kielitunnuksen sisältävää tiedostonimeä:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

Kun käännös puuttuu, sivusto palaa englanniksi. Käännöksen tulee säilyttää koodi, asetusnimet, varoitukset ja linkit samalla kun käytetään kohdekielen luonnollista terminologiaa.

## Laajuus

Tämän dokumentaatiopuun kohteena on MRBS 1.12.2. Myöhempää versiota kuvaavien muutosten on päivitettävä näkyvä version laajuus tai ne on kehitettävä kyseisen julkaisun dokumentaatiosarjassa.
