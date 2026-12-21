# Installazione

Un'installazione MRBS è composta da tre parti: file dell'applicazione, tabelle del database e configurazione del sito.

## 1. Installare i file dell'applicazione

Scarica MRBS 1.14.0 e decomprimilo al di fuori della directory pubblica del server web. Pubblica il contenuto della directory `web/` all'URL dal quale MRBS dovrà essere raggiungibile.

Ad esempio:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Configurare il server Web in modo che `/var/www/mrbs` sia la radice del documento dell'applicazione o sia esposto come percorso dedicato.

!!! warning "Pubblica solo la directory dell'applicazione"

    La versione contiene script di database e file di progetto esterni a `web/`. Non è necessario che siano accessibili al pubblico.

## 2. Creare il database

=== "MySQL o MariaDB"

    Creare il database, quindi caricare lo schema fornito con la release:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Crea un database UTF-8 e carica lo schema PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Controlla `grant.pg.sql` se l'account del database utilizzato dall'applicazione richiede autorizzazioni esplicite.

Gli script dello schema utilizzano il prefisso della tabella `mrbs_`. Se modifichi `$db_tbl_prefix`, applica lo stesso prefisso in modo coerente allo schema.

## 3. Creare la configurazione

Copia il file di esempio:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Modifica `config.inc.php` e imposta almeno il fuso orario e la connessione al database:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Salva `$db_login` e `$db_password` in un file esterno alla radice web. Includilo in `config.inc.php` con un percorso assoluto.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Per PostgreSQL, utilizzare:

```php
$dbsys = "pgsql";
```

Consenti la lettura di entrambi i file solo all’account del server web e agli amministratori fidati.

Con `db`, per reimpostare la password occorre indicare in `$url_base` l’URL pubblico completo di protocollo, host e percorso. Altrimenti il collegamento è nascosto e le richieste tornano alla pagina di accesso.

## 4. Apri MRBS

Visita l'URL configurato, ad esempio:

```text
https://rooms.example.org/
```

Con il metodo di autenticazione predefinito `db`, MRBS richiede di creare il primo amministratore. Continua con [Prima configurazione](first-setup.md).

## Proprietà della configurazione

Non modificare `systemdefaults.inc.php` o `areadefaults.inc.php`. Copia solo le impostazioni che devi sovrascrivere in `config.inc.php`.

Questa separazione è importante durante gli aggiornamenti:

- `systemdefaults.inc.php` contiene le impostazioni predefinite dell'applicazione;
- `areadefaults.inc.php` contiene le impostazioni predefinite per le aree appena create;
- `config.inc.php` contiene le sostituzioni specifiche dell'installazione.
