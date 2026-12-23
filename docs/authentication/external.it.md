# Provider di identità esterni

MRBS 1.14.2 può integrarsi con diversi sistemi di identità esistenti. Preferisci il metodo già utilizzato e supportato dalla tua organizzazione.

## CAS

Configurare l'host CAS, la porta e il contesto e fornire un percorso del certificato CA attendibile.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Mantieni la convalida del server abilitata in produzione.

## SAML

Il supporto SAML utilizza un'installazione SimpleSAMLphp esistente. Configura il percorso assoluto, l'origine di autenticazione e la mappatura degli attributi:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Associa al nome utente MRBS un'identità univoca e immutabile. Verifica sia il corretto funzionamento sia il comportamento in caso di attributi mancanti o modificati.

## WordPress e Joomla

Questi metodi caricano il CMS circostante e ne riutilizzano account e ruoli. Configurare il percorso di installazione relativo e mappare esplicitamente i ruoli utente e amministratore.

Gli aggiornamenti al CMS possono influire sul comportamento di integrazione. Testa l'accesso a MRBS dopo ogni aggiornamento del CMS.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

L'integrazione Wix utilizza una chiave API del sito e informazioni sul badge o sul profilo. Mantieni le credenziali API fuori dal repository e utilizza le autorizzazioni più limitate disponibili.

## Database esterno

`db_ext` legge gli utenti da un database SQL separato. Se possibile, configura un account dedicato con accesso in sola lettura e seleziona il formato corretto delle password.

## Programma esterno

Il metodo `ext` delega l'autenticazione a un programma configurato. Considera sensibili il programma e tutti i suoi argomenti. Evita l'interpolazione nella shell, limita i permessi del file system e non registrare mai le password.

Con `ext` e `nw` passare gli argomenti contenenti spazi in un array. Le stringhe vengono divise in corrispondenza degli spazi anche tra virgolette.

**`ext`**

```php
$auth['type'] = 'ext';
$auth['prog'] = '/usr/local/bin/check-user';
$auth['params'] = ['/etc/room service/users', '#USERNAME#', '#PASSWORD#'];
```

**`nw`** · `-S … -U username` · STDIN (`password`)

```php
$auth['type'] = 'nw';
$auth['prog'] = '/usr/local/bin/check-netware';
$auth['params'] = ['Server A'];
```

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## POP3

Per impostazione predefinita, POP3 con USER/PASS richiede una connessione cifrata.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Lista di controllo per l'implementazione

- Verifica il certificato TLS del provider di identità.
- Mappa esplicitamente gli amministratori.
- Verifica la disconnessione e la scadenza della sessione.
- Verifica gli utenti disabilitati e rimossi.
- Definire il comportamento durante i tempi di inattività del provider.
- Mantenere una procedura di ripristino per errori di configurazione.
