# Millora aquest manual

El manual es manté en format Markdown al directori `docs/` i es genera amb MkDocs.

## Vista prèvia local

Creeu un entorn virtual i instal·leu les dependències de documentació:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Obriu l'adreça local impresa per MkDocs. La vista prèvia es reconstrueix quan canvia un fitxer font.

## Validació del lloc

Abans d'obrir una sol·licitud d'integració:

```console
mkdocs build --strict
```

La compilació estricta informa de les entrades de navegació que falten, dels enllaços no vàlids detectats per MkDocs i dels avisos de configuració.

## Principis d'escriptura

- Escriviu per a una tasca i un públic concrets.
- Indiqueu la versió d'MRBS quan el comportament sigui específic de la versió.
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

Quan falta una traducció, el lloc recorre a l'anglès. Les traduccions han de conservar el codi, els noms dels paràmetres, els avisos i els enllaços, i alhora emprar una terminologia natural en la llengua de destinació.

## Àmbit

Aquest arbre de documentació correspon a MRBS 1.12.2. Els canvis que descriguin una versió posterior han d'actualitzar l'abast de versió visible o desenvolupar-se en el conjunt de documentació d'aquella versió.
