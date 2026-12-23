# Ricerca e rapporti

La ricerca aiuta gli utenti a trovare le prenotazioni. I report forniscono risultati strutturati per un intervallo di date e possono essere esportati.

## Cerca

Utilizza la ricerca quando conosci parte del titolo, della descrizione, dell'autore o di un altro campo indicizzato della prenotazione. I risultati sono impaginati; la dimensione predefinita della pagina è controllata da `$search["count"]`.

I campi privati e i dettagli della prenotazione rimangono soggetti al controllo degli accessi.

## Rapporti

I report possono essere filtrati per:

- intervallo di date;
- zona o sala;
- tipologia di prenotazione;
- creatore;
- descrizione o altri campi di prenotazione; e
- campi personalizzati aggiunti al database.

Il periodo di report predefinito è di 60 giorni in MRBS 1.14.2.

## Esportazione

A seconda del report e della configurazione dell'installazione, i risultati possono essere scaricati come CSV, foglio di calcolo o altri formati supportati.

Le voci del calendario possono anche essere esportate come dati iCalendar. Questo è destinato allo scambio con client di calendario e altri sistemi di pianificazione.

L’esportazione CSV antepone un apostrofo ai testi che iniziano con `=`, `+`, `-`, `@`, `TAB`, `CR`. I valori numerici restano invariati.

```text
@team  →  '@team
-12    →  -12
```

## Rapporti pubblici

Gli amministratori possono esporre report selezionati senza la normale autenticazione utilizzando chiavi di report e liste consentite. Questo è disabilitato per impostazione predefinita.

!!! warning

    L'accesso ai report pubblici può rivelare informazioni sulla prenotazione. Limita le aree e le sale consentite, utilizza chiavi non identificabili e verifica il risultato mentre sei disconnesso prima di pubblicare un collegamento.