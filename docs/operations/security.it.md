# Sicurezza

La sicurezza dipende dal server web, dalla configurazione di PHP, dal database, da MRBS e dal provider di identità selezionato.

## Mantieni il software aggiornato

- **1.14.2** · MRBS ignora la vecchia chiave di firma nota a tutti e associa per impostazione predefinita le sessioni con cookie all’indirizzo IP del client.
- **1.14.1** · MRBS blocca i reindirizzamenti verso altri siti tramite link di accesso manipolati.
- **1.14.0** · Questa versione corregge vulnerabilità XSS nei messaggi di importazione dei calendari e nella vista di stampa di DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Rimuovi dalla directory web le vecchie copie di `checklang.php`.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [Note di rilascio di MRBS 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Mantieni PHP, il database, il server web e il sistema operativo entro i cicli di vita dei fornitori supportati.

## Proteggi la configurazione e la trasmissione

- Servire MRBS su HTTPS.
- Limita l'accesso a `config.inc.php`.
- Mantieni il database, SMTP, LDAP e le credenziali API fuori dal controllo del codice sorgente.
- Verifica TLS peer e nomi host.
- Ruotare le credenziali dopo sospetta esposizione.

## Privilegi del database

Utilizza un account del database dedicato all'applicazione e concedigli soltanto i privilegi necessari. Se possibile, usa un account distinto per le modifiche allo schema durante gli aggiornamenti.

I backup contengono dati di prenotazione e utente e richiedono la stessa protezione del database di produzione.

## Accesso pubblico

Esamina esplicitamente il comportamento di disconnessione:

- visibilità dei dettagli della prenotazione;
- prenotazioni private;
- ricerche e relazioni pubbliche;
- modalità chiosco;
- esportazioni di calendari; e
- nomi di registrazione.

Utilizzare `$auth['deny_public_access']` quando tutti gli accessi richiedono una sessione.

## File di installazione

Non esporre utilità di test, script SQL, backup, registri o copie di configurazione tramite il server web. File come `testdata.php` sono a scopo di test e non devono rimanere pubblicamente raggiungibili.

## Registrazione

Registra gli errori operativi senza credenziali o contenuti di prenotazione privati. La registrazione delle credenziali è disabilitata per impostazione predefinita e dovrebbe rimanere disabilitata:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

Per impostazione predefinita, MRBS maschera nomi utente, password e chiavi di reimpostazione e dei report nei dati GET e POST del registro degli errori.

## Revisione di routine

Revisionare regolarmente:

- account amministratore;
- contatti dell'amministratore dell'area e della sala;
- chiavi di rapporto pubbliche;
- segreti del provider di identità;
- ripristino del backup;
- aggiornamenti delle dipendenze e dei rilasci; e
- registri Web e delle applicazioni per accessi imprevisti.
