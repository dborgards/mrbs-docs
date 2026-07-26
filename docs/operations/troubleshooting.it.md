# Risoluzione dei problemi

Inizia con il sintomo, quindi verifica il livello pertinente senza esporre le credenziali.

## Pagina vuota o errore del server

1. Controlla il server web e i log degli errori PHP.
2. Conferma che la versione PHP soddisfi i requisiti.
3. Controlla la sintassi PHP:

   ```console
   php -l config.inc.php
   ```

4. Verifica le autorizzazioni del file e il percorso di inclusione di PHP.
5. Conferma che le estensioni richieste sono caricate.

## La connessione al database non riesce

Controlla `$dbsys`, host, porta, nome del database, nome utente, password e prefisso della tabella. Conferma che il driver PDO corrispondente sia installato e verifica l'accesso alla rete o al socket dall'host dell'applicazione.

Non incollare le credenziali di produzione in un problema.

## L'accesso non riesce

Determinare se l'errore riguarda la gestione della sessione o la verifica delle credenziali. Quindi controlla:

- i configurati `$auth["session"]` e `$auth["type"]`;
- disponibilità del provider di identità e TLS;
- filtri utente, ruoli, gruppi o attributi;
- account disabilitati o scaduti; e
- PHP estensioni richieste dal backend.

Mantenere una procedura di ripristino separata per l'accesso come amministratore.

## I tempi sono sbagliati

Verifica il fuso orario della stanza, il fuso orario dell'area, il fuso orario globale `$timezone`, PHP e la transizione all'ora legale. Utilizza il fuso orario delle stanze, non necessariamente quello del server o dell'amministratore.

## L'e-mail non arriva

Verifica l'evento abilitato e il ruolo del destinatario, quindi controlla l'indirizzo del mittente, il backend, il trasporto SMTP, l'autenticazione, TLS e i log del server di posta. Prova a creare, modificare ed eliminare separatamente.

## Una modifica alla configurazione non ha alcun effetto

Le cause comuni includono:

- modifica di un file predefinito invece di `config.inc.php`;
- modificare le impostazioni predefinite dell'area quando l'area esistente dispone di impostazioni del database;
- modificare una distribuzione o un sito diverso in modalità multisito;
- PHP caching del codice operativo; e
- un'assegnazione di configurazione successiva sovrascrive quella precedente.

## Raccogli dati diagnostici utili

Registra la versione MRBS, la versione PHP, il tipo di database, l'elenco delle estensioni pertinenti, l'errore esatto, la pagina interessata e la riproduzione minima. Oscura credenziali, identificatori di sessione, indirizzi e-mail e dati di prenotazione privati.