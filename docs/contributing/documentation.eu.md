# Hobetu eskuliburu hau

Eskuliburua Markdown gisa mantentzen da `docs/` direktorioan eta MkDocs-ekin eraikia.

## Tokiko aurrebista

Sortu ingurune birtual bat eta instalatu dokumentazioaren menpekotasunak:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Ireki MkDocs-ek inprimatutako tokiko helbidea. Aurrebista berreraikitzen da iturburu-fitxategi bat aldatzen denean.

## Baliozkotu gunea

Tira-eskaera bat ireki aurretik:

```console
mkdocs build --strict
```

Eraikuntza zorrotzak nabigazio-sarrerak falta direla, MkDocs-ek detektatu dituen esteka baliogabeak eta konfigurazio-abisuak ematen ditu.

## Idazteko printzipioak

- Idatzi zeregin eta publiko zehatz baterako.
- Adierazi MRBS bertsioa portaera bertsioaren espezifikoa denean.
- Hobestu probatutako adibideak zerrenda zehatzen aldean.
- Inoiz ez sartu benetako kredentzialak edo erreserba datu pribatuak.
- Lotu erlazionatutako zereginak atal handiak bikoiztu beharrean.
- Eguneratu erabilgarri dauden itzulpen guztiak praktikoa denean.

## Itzulpenak

Ingelesa da erreferentziazko testua. Alemanezko, frantsesezko eta gaztelaniazko orrialdeek bide erlatibo bera erabiltzen dute tokiko atzizki batekin:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

Itzulpen bat falta denean, gunea ingelesera itzultzen da. Itzulpen batek kodea gorde behar du, izenak, abisuak eta estekak ezarriz xede-hizkuntzan terminologia naturala erabiltzen duen bitartean.

## Eremua

Dokumentazio-zuhaitz honek MRBS 1.12.2 du helburu. Beranduagoko bertsio bat deskribatzen duten aldaketek ikusgai dagoen bertsio-esparrua eguneratu behar dute edo bertsio horretarako ezarritako dokumentazioan garatu behar dira.