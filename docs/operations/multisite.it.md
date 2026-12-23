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

Indicare un solo nome di directory per `site`. MRBS restituisce HTTP 403 per `.`, `..` o nomi che contengono `/`, `\` o un byte nullo.

## Modello di isolamento

Ogni sito dovrebbe utilizzare almeno il proprio prefisso di tabella:

```php
$db_tbl_prefix = 'example_';
```

La configurazione del sito può anche sovrascrivere tema, autenticazione, posta e altre impostazioni.

!!! warning

    La modalità multisito condivide il codice dell'applicazione e non garantisce un forte isolamento tra i tenant. Un errore di configurazione o una vulnerabilità dell'applicazione possono interessare più siti. Utilizza installazioni separate quando è necessario un isolamento più rigoroso.

## Considerazioni operative

- Esegui il backup delle tabelle e della configurazione di ogni sito.
- Applica gli aggiornamenti a tutti i siti insieme perché condividono il codice.
- Verifica l'autenticazione separatamente per ciascun sito.
- Assicurati che i collegamenti generati mantengano la selezione del sito.
- Verifica la modalità tutto schermo e i report pubblici in ogni contesto del sito.
- Documenta i prefissi delle tabelle per evitare interventi accidentali sul sito sbagliato.

L'autenticazione multisito di WordPress non è supportata dall'integrazione MRBS 1.14.2.

[Reimpostazione della password](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
