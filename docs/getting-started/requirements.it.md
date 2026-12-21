# Requisiti

MRBS 1.14.0 è un'applicazione PHP supportata da MySQL, MariaDB o PostgreSQL. Preparare il server delle applicazioni e il database prima di installare i file.

## Piattaforma supportata

| Componente | Minimo | Consigliato |
| --- | --- | --- |
| PHP | 7.2.5 | Una versione PHP attualmente supportata |
| MySQL | 5.5.3 | 5.7.5 o successiva |
| MariaDB | Versione compatibile MySQL | 10.0.2 o successiva |
| PostgreSQL | 8.2 | Una versione PostgreSQL attualmente supportata |
| Navigatore | Browser moderno | JavaScript abilitato |

MRBS può essere eseguito su qualsiasi server Web supportato da PHP. Apache, nginx con PHP-FPM e IIS sono scelte comuni.

!!! note "Ambito della versione"

    Questi sono i requisiti pubblicati con MRBS 1.14.0. Il sistema operativo e il fornitore del database potrebbero imporre versioni supportate più recenti.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md)

## Estensioni PHP

Installa l'estensione per il database che intendi utilizzare, insieme alle estensioni richieste e consigliate di seguito.

| Estensione | Stato | Scopo |
| --- | --- | --- |
| `iconv` | Necessario | Conversione dei set di caratteri e internazionalizzazione |
| `pdo_mysql` | Richiesto per MySQL/MariaDB | Connessione al database |
| `pdo_pgsql` | Richiesto per PostgreSQL | Connessione al database |
| `intl` | Raccomandato | Formattazione e fascicolazione compatibili con le impostazioni locali |
| `mbstring` | Raccomandato | Gestione di stringhe multibyte |

Altre funzionalità possono richiedere estensioni aggiuntive. LDAP esigenze di autenticazione `ldap`; L'autenticazione IMAP richiede `imap`; e alcune integrazioni hanno i propri requisiti.

Controlla l'installazione attiva da riga di comando PHP con:

```console
php --version
php --modules
```

Il server web potrebbe utilizzare un'installazione PHP diversa. Dopo la configurazione, un amministratore può aprire **Help** in MRBS per vedere la versione PHP e le estensioni caricate utilizzate dall'applicazione web.

## Accesso al database

Creare:

- un database vuoto per MRBS;
- un account di database MRBS può essere utilizzato in fase di esecuzione; e
- credenziali con diritti di modifica dello schema per l'installazione e gli aggiornamenti.

L'account usato per gli aggiornamenti può essere distinto dall'account con privilegi ridotti utilizzato normalmente dall'applicazione. Esegui sempre il backup del database prima di un aggiornamento.

## Prima di continuare

Dovresti sapere:

- il fuso orario delle sale prenotate;
- se utilizzerai MySQL/MariaDB o PostgreSQL;
- l'host del database, il nome, il nome utente e la password;
- l'URL pubblico al quale verrà servito MRBS; e
- quale [metodo di autenticazione](../authentication/index.md) intendi utilizzare.

Continua con [Installazione](installation.md).
