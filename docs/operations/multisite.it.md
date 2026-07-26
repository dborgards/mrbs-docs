# Multisito

La modalità multisito consente all'installazione del codice MRBS di servire diversi siti logicamente separati.

```php
$multisite = true;
```

Ogni sito ha una directory di configurazione:

```text
sites/
└── example/
    └── config.inc.php
```

I siti vengono selezionati utilizzando la stringa di query:

```text
https://rooms.example.org/?site=example
```

## Modello di isolamento

Ogni sito dovrebbe utilizzare almeno il proprio prefisso di tabella:

```php
$db_tbl_prefix = 'example_';
```

La configurazione del sito può anche sovrascrivere tema, autenticazione, posta e altre impostazioni.

!!! warning

    Il multisito è un codice applicativo condiviso, non un forte isolamento del tenant. Un errore di configurazione o una vulnerabilità dell'applicazione possono interessare più di un sito. Utilizzare distribuzioni separate laddove è richiesto un isolamento più forte.

## Considerazioni operative

- Esegui il backup delle tabelle e della configurazione di ogni sito.
- Applica gli aggiornamenti a tutti i siti insieme perché condividono il codice.
- Testare l'autenticazione separatamente per ciascun sito.
- Assicurati che i collegamenti generati mantengano la selezione del sito.
- Verifica la modalità tutto schermo e i report pubblici in ogni contesto del sito.
- Prefissi della tabella dei documenti per evitare la manutenzione accidentale tra siti.

L'autenticazione multisito di WordPress non è supportata dall'integrazione MRBS 1.12.2.