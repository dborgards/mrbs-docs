# Millora aquest manual

El manual es manté com a Markdown al `docs/` directori i construït amb MkDocs.

## Vista prèvia local

Creeu un entorn virtual i instal·leu les dependències de documentació:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Obriu l'adreça local impresa per MkDocs. La vista prèvia es reconstrueix quan canvia un fitxer font.

## Valida el lloc

Abans d'obrir una sol·licitud d'extracció:

```console
mkdocs build --strict
```

La compilació estricta informa de les entrades de navegació que falten, dels enllaços no vàlids detectats per MkDocs i dels avisos de configuració.

## Principis d'escriptura

- Escriu per a una tasca i un públic concrets.
- Indica la versió de MRBS quan el comportament sigui específic de la versió.
- Preferiu els exemples provats a les llistes exhaustives.
- No inclogueu mai credencials reals ni dades de reserva privades.
- Enllaceu tasques relacionades en lloc de duplicar seccions grans.
- Actualitzeu totes les traduccions disponibles quan sigui pràctic.

## Traduccions

L'anglès és el text de referència. Les pàgines d'alemany, francès i espanyol utilitzen el mateix camí relatiu amb un sufix de configuració regional:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

Quan falta una traducció, el lloc torna a l'anglès. Una traducció hauria de conservar el codi, establir noms, advertències i enllaços mentre utilitza terminologia natural en l'idioma de destinació.

## Àmbit

Aquest arbre de documentació està orientat a MRBS 1.12.2. Els canvis que descriuen una versió posterior han d'actualitzar l'àmbit de la versió visible o desenvolupar-se a la documentació establerta per a aquesta versió.