# Autenticazione del database

Il metodo predefinito `db` memorizza utenti, hash delle password, campi del profilo e livelli di accesso nel database MRBS.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Primo amministratore

In un'installazione vuota, MRBS richiede il primo account amministratore. Successivamente, gli amministratori gestiscono gli utenti tramite l'interfaccia web.

## Amministrazione utenti

L'autenticazione del database supporta:

- creazione e cancellazione utenti;
- livelli di accesso dell'amministratore;
- modifiche e reimpostazioni della password;
- campi del profilo come nome visualizzato ed e-mail; e
- protezione dei campi selezionati dalle modifiche dell'utente.

I campi protetti predefiniti sono:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

Attivare questa opzione per richiedere indirizzi e-mail univoci. Verificare prima la presenza di duplicati.

```php
$auth['db']['unique_email'] = true;
```

## Reimpostazione della password

Con `db`, per reimpostare la password occorre indicare in `$url_base` l’URL pubblico completo di protocollo, host e percorso. Altrimenti il collegamento è nascosto e le richieste tornano alla pagina di accesso.

```php
$url_base = "https://example.org/mrbs";
```

La reimpostazione della password dipende da un indirizzo e-mail utente valido e dalla posta in uscita correttamente configurata. La chiave di ripristino ha una durata limitata:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Testa l'intero flusso di ripristino prima di fare affidamento su di esso per il recupero dell'account.

## Cancellazione utente

MRBS può impedire la cancellazione degli utenti referenziati dalle prenotazioni:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Ciò può preservare l'attribuzione e l'integrità del reporting. Decidi se la tua politica di conservazione e privacy favorisce la conservazione del record dell'account o la rimozione dei dati personali.

## Guida operativa

- Assegna a ogni persona un account individuale.
- Non condividere le credenziali di amministratore.
- Proteggi la consegna della posta utilizzata per la reimpostazione della password.
- Esamina regolarmente gli account amministratore.
- Esegui il backup del database, perché contiene l'intero archivio delle identità.
