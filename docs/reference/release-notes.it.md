# Note di rilascio di MRBS 1.12.2

MRBS 1.12.2 è stato rilasciato il 26 maggio 2026. Questo manuale è stato scritto per quella versione.

## Sicurezza

Il rilascio include:

- prevenzione dei reindirizzamenti aperti;
- correzioni per potenziali reindirizzamenti aperti in diversi percorsi;
- una correzione del reindirizzamento aperto in modalità kiosk, tracciata come CVE-2026-46688; e
- una correzione della falsificazione delle richieste lato server correlata all'importazione, tracciata come CVE-2026-46382.

## Compatibilità e manutenzione

I cambiamenti notevoli includono:

- correzioni di compatibilità con PHP 8.5;
- rilevamento migliorato dei driver PDO mancanti;
- raccomandazioni per le estensioni `intl` e `mbstring`;
- aggiornamenti di PHPMailer;
- miglioramenti nella gestione delle impostazioni locali e della lingua; e
- dati aggiornati sull'URL del fuso orario.

## Miglioramenti funzionali

La versione aggiunge o migliora:

- componenti iCalendar;
- importazione ed esportazione di campi personalizzati;
- valori predefiniti per i campi personalizzati di nuova voce;
- ordinamento degli utenti senza distinzione tra maiuscole e minuscole;
- gestione della politica di prenotazione per gli amministratori; e
- comportamento del chiosco nelle installazioni multisito.

Per la cronologia completa delle modifiche, leggere il file `NEWS` fornito con MRBS 1.12.2.

!!! note

    Le note di rilascio riepilogano le modifiche, ma non sostituiscono la [procedura di aggiornamento](../operations/upgrading.md) né la revisione della configurazione locale.
