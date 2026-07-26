# Forbedre denne manual

Manualen vedligeholdes som Markdown i mappen `docs/` og er bygget med MkDocs.

## Lokal preview

Opret et virtuelt miljø og installer dokumentationsafhængighederne:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Åbn den lokale adresse udskrevet af MkDocs. Forhåndsvisningen genopbygges, når en kildefil ændres.

## Valider webstedet

Før du åbner en pull-anmodning:

```console
mkdocs build --strict
```

Den strenge build rapporterer manglende navigationsindgange, ugyldige links opdaget af MkDocs og konfigurationsadvarsler.

## Skriveprincipper

- Skriv til en bestemt opgave og målgruppe.
- Angiv MRBS-versionen, når adfærd er udgivelsesspecifik.
- Foretrækker testede eksempler frem for udtømmende lister.
- Inkluder aldrig ægte legitimationsoplysninger eller private bookingdata.
- Link relaterede opgaver i stedet for at duplikere store sektioner.
- Opdater alle tilgængelige oversættelser, når det er praktisk muligt.

## Oversættelser

Engelsk er referenceteksten. Tyske, franske og spanske sider bruger den samme relative sti med et lokalitetssuffiks:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

Når der mangler en oversættelse, falder siden tilbage til engelsk. En oversættelse skal bevare kode, indstillingsnavne, advarsler og links, mens der bruges naturlig terminologi på målsproget.

## Omfang

Dette dokumentationstræ er målrettet MRBS 1.12.2. Ændringer, der beskriver en senere udgivelse, skal opdatere det synlige versionsomfang eller udvikles i dokumentationssættet for den pågældende udgivelse.