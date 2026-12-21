# Autenticazione LDAP

L'autenticazione LDAP verifica gli utenti MRBS rispetto a una directory LDAP come OpenLDAP o Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

L'estensione PHP LDAP deve essere installata.

## Impostazioni di connessione

Configura i server di directory, la versione del protocollo, la sicurezza del trasporto, il nome distinto di base e i filtri di ricerca in `config.inc.php`. Copia le impostazioni LDAP rilevanti da `systemdefaults.inc.php` prima di modificarle.

Per impostazione predefinita, l’autenticazione LDAP con password richiede LDAPS o StartTLS. Se StartTLS fallisce, la connessione viene sempre rifiutata.

- LDAPS · `$ldap_host = 'ldaps://ldap.example.org';`
- StartTLS · `$ldap_host = 'ldap://ldap.example.org';` · `$ldap_tls = true;`

Installa e verifica la catena di certificati del server di directory. Non disabilitare la verifica per aggirare un problema relativo al certificato.

## Ricerca utente

Il nome di accesso viene individuato utilizzando l'attributo utente e il filtro configurati. I layout delle directory differiscono, quindi prova con:

- un utente normale;
- un amministratore;
- un utente esterno all'unità organizzativa consentita;
- un account disabilitato; e
- un nome utente contenente caratteri non ASCII validi, se applicabile.

[`ldap_escape()`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/web/lib/MRBS/Auth/AuthLdap.php)
· `LDAP_ESCAPE_FILTER` / `LDAP_ESCAPE_DN`

## Gruppi e amministratori

MRBS può utilizzare gli attributi della directory e l'appartenenza ai gruppi per identificare o descrivere gli utenti. Assicurati che il comportamento dei gruppi nidificati corrisponda alla directory e al documento a cui i gruppi concedono l'amministrazione MRBS.

## Mappatura degli attributi

Le mappature opzionali possono recuperare indirizzi email e nomi visualizzati:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

I nomi degli attributi e i formati restituiti variano tra le implementazioni LDAP.

## Risoluzione dei problemi in sicurezza

LDAP le opzioni di debug possono esporre i dettagli della directory. Abilitali solo per un test limitato, limita l'accesso all'output e disabilitali subito dopo.

Quando l'accesso fallisce, controlla il trasporto e i certificati prima di modificare i filtri di ricerca o le credenziali.
