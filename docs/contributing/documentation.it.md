# Migliora questo manuale

Il manuale è scritto in Markdown nella directory `docs/` e generato con MkDocs.

## Anteprima locale

Crea un ambiente virtuale e installa le dipendenze della documentazione:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Apri l'indirizzo locale stampato da MkDocs. L'anteprima viene ricostruita quando un file di origine cambia.

## Convalidare il sito

Prima di aprire una pull request:

```console
mkdocs build --strict
```

La build rigorosa segnala voci di navigazione mancanti, collegamenti non validi rilevati da MkDocs e avvisi di configurazione.

## Principi di scrittura

- Scrivi per un compito e un pubblico specifici.
- Indica la versione MRBS quando il comportamento è specifico della versione.
- Preferisci esempi testati rispetto a elenchi esaustivi.
- Non includere mai credenziali reali o dati di prenotazione privati.
- Collega attività correlate invece di duplicare sezioni di grandi dimensioni.
- Aggiorna tutte le traduzioni disponibili quando possibile.

## Traduzioni

L'inglese è il testo di riferimento. Le pagine tedesche, francesi e spagnole utilizzano lo stesso percorso relativo con un suffisso locale:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

Quando manca una traduzione, il sito utilizza la pagina inglese. Una traduzione deve preservare il codice, i nomi delle impostazioni, gli avvisi e i collegamenti, usando una terminologia naturale nella lingua di destinazione.

## Ambito

Questo albero della documentazione è rivolto a MRBS 1.12.2. Le modifiche che descrivono una versione successiva devono aggiornare l'ambito della versione visibile o essere sviluppate nella documentazione impostata per quella versione.
