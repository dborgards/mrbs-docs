# Provider di identità esterni

MRBS 1.12.2 può integrarsi con diversi sistemi di identità esistenti. Preferisci il metodo già utilizzato e supportato dalla tua organizzazione.

## CAS

Configurare l'host CAS, la porta e il contesto e fornire un percorso del certificato CA attendibile.

```php
$auth["type"] = "cas";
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
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Associa un'identità immutabile e univoca al nome utente MRBS. Testare l'assenza e le modifiche degli attributi, nonché il percorso di successo.

## WordPress e Joomla

Questi metodi caricano il CMS circostante e ne riutilizzano account e ruoli. Configurare il percorso di installazione relativo e mappare esplicitamente i ruoli utente e amministratore.

Gli aggiornamenti al CMS possono influire sul comportamento di integrazione. Testa l'accesso a MRBS dopo ogni aggiornamento del CMS.

## Wix

L'integrazione Wix utilizza una chiave API del sito e informazioni sul badge o sul profilo. Mantieni le credenziali API fuori dal repository e utilizza le autorizzazioni più limitate disponibili.

## Banca dati esterna

`db_ext` legge gli utenti da un database SQL separato. Configura un account database dedicato di sola lettura, ove possibile, e seleziona il formato corretto della password.

## Programma esterno

Il metodo `ext` passa il lavoro di autenticazione a un eseguibile configurato. Trattare il programma e ogni argomento come sensibile alla sicurezza. Evita l'interpolazione della shell, limita i permessi del filesystem e non registrare mai le password.

## Lista di controllo per l'implementazione

- Verifica il provider di identità TLS.
- Amministratori della mappa in modo esplicito.
- Testare il logout e la scadenza della sessione.
- Testare gli utenti disabilitati e rimossi.
- Definire il comportamento durante i tempi di inattività del provider.
- Mantenere una procedura di ripristino per errori di configurazione.