# Aggiornamento

Pianificare un aggiornamento MRBS come modifica dell'applicazione e del database.

## Prima dell'aggiornamento

1. Leggi le note di rilascio per ogni versione incrociata.
2. Eseguire il backup del database e verificare che possa essere ripristinato.
3. Esegui il backup di `config.inc.php`, temi personalizzati, file FAQ del sito e altre modifiche locali.
4. Registra l'attuale PHP, database, autenticazione e configurazione della posta.
5. Pianificare una finestra di manutenzione per i sistemi di produzione.

!!! warning

    Non sovrascrivere l'installazione e presupporre che le modifiche locali sopravvivano. Confronta la tua configurazione con il nuovo esempio e riapplica le sostituzioni intenzionali.

## 1.12.x → 1.13.3

[Note di rilascio di MRBS 1.13.3](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

Con `db`, per reimpostare la password occorre indicare in `$url_base` l’URL pubblico completo di protocollo, host e percorso. Altrimenti il collegamento è nascosto e le richieste tornano alla pagina di accesso.

```php
$url_base = "https://example.org/mrbs";
```

- Con `ext` e `nw` passare gli argomenti contenenti spazi in un array. Le stringhe vengono divise in corrispondenza degli spazi anche tra virgolette.
- L’esportazione CSV antepone un apostrofo ai testi che iniziano con `=`, `+`, `-`, `@`, `TAB`, `CR`. I valori numerici restano invariati.
- Rimuovere `$clipped`. La vista mensile usa ancora `$clipped_month`.

[Programma esterno](../authentication/external.md) · [Ricerca e rapporti](../user-guide/search-and-reports.md)

## Sostituisci i file dell'applicazione

Installare una copia pulita della nuova versione. Riporta file specifici del sito, non vecchi file dell'applicazione.

In particolare:

- iniziare dal nuovo `config.inc.php-sample`;
- trasferire i valori richiesti dal vecchio `config.inc.php`;
- riapplicare deliberatamente temi personalizzati e contenuti delle FAQ; e
- non sostituire i nuovi file predefiniti con vecchie copie.

## Aggiornamento della banca dati

Lo schema standard rimane alla versione 82. Non rieseguire gli script di installazione.

MRBS aggiorna automaticamente gli schemi storici supportati alla prima esecuzione dell'applicazione. Potrebbe richiedere credenziali del database con diritti di alterazione delle tabelle.

Utilizza un account dedicato agli aggiornamenti se il normale account del database dell'applicazione non può modificare lo schema.

## Verifica

Controllare host e percorso del link nell’e-mail di reimpostazione. Prenotare contemporaneamente la stessa sala alla stessa ora in due sessioni. Deve riuscire una sola prenotazione.

Dopo l'aggiornamento, prova:

- login e logout;
- accesso amministratore;
- visualizzazioni giornaliere, settimanali e mensili;
- creare, modificare ed eliminare;
- prenotazioni ricorrenti;
- approvazione e registrazione ove abilitata;
- ricerca, report ed esportazione;
- consegna della posta elettronica; e
- procedure di autenticazione o integrazione come LDAP, SAML o accesso tramite CMS.

Controlla la pagina **Guida** dell'amministratore per verificare le versioni previste di MRBS e dello schema.

## Rollback

Un rollback richiede sia i file dell'applicazione precedenti che un backup del database compatibile. Il ripristino solo dei file potrebbe lasciare la vecchia applicazione connessa a uno schema più recente.
