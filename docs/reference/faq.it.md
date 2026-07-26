# Domande frequenti

Queste domande frequenti condensano le domande ricorrenti relative ai problemi di supporto aperti e chiusi MRBS. Le risposte sono state verificate rispetto a MRBS 1.12.2; una vecchia soluzione alternativa non è inclusa semplicemente perché è apparsa una volta in un problema.

## Come è stata selezionata questa FAQ

La revisione ha riguardato questioni che riportano almeno una di queste etichette: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, e `custom view help`.

Al 26 luglio 2026, la sola etichetta `support request` conteneva 3.076 numeri: 1.590 aperti e 1.486 chiusi. Molti sono casi storici importati, personalizzazioni una tantum, richieste di funzionalità o domande senza una risposta confermata. Di seguito sono incluse solo le domande ricorrenti con una risposta ancora utile per la versione 1.12.2. I collegamenti ai problemi forniscono la provenienza, non una sostituzione del riferimento alla configurazione corrente.

## Installazione e diagnosi

### Perché vedo una pagina vuota o HTTP 500?

Leggi prima il server web e i log degli errori PHP. Una pagina bianca è solo il sintomo visibile; l'errore utile è normalmente in un registro. Quindi controlla:

1. la versione PHP supportata e le estensioni richieste;
2. `config.inc.php` con `php -l config.inc.php`;
3. connettività al database e driver PDO corrispondente;
4. i permessi dei file e la configurazione PHP attiva; e
5. se la richiesta non riuscita raggiunge l'installazione MRBS prevista.

Non abilitare la visualizzazione pubblica degli errori PHP su un sistema di produzione e non incollare le credenziali in un problema. Vedi [Risoluzione dei problemi](../operations/troubleshooting.md). L'originale [caso di supporto n. 1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) non aveva alcuna correzione specifica del prodotto confermata, motivo per cui questa risposta inizia con le prove dei registri locali.

### Perché l'accesso al database non riesce su cPanel o hosting condiviso?

Utilizza il database e il nome utente esatti creati dal pannello di controllo dell'hosting. cPanel spesso prefissa entrambi con il nome dell'account di hosting. Verificare inoltre che l'utente disponga dei privilegi su quel database. `SQLSTATE[28000]` o "Accesso negato per l'utente" è un errore di autenticazione o concessione del database, non un errore di tabella MRBS.

Mantieni `$db_database`, `$db_login` e `$db_password` coerenti con i valori del pannello di controllo. Creare lo schema solo dopo che la connessione ha esito positivo. Vedi [numero n. 3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) e [Installazione](../getting-started/installation.md).

### Perché una modifica alla configurazione non ha alcun effetto?

Verifica di aver modificato il file `config.inc.php` caricato da questa distribuzione e sito. I valori assegnati successivamente sovrascrivono quelli precedenti. Le impostazioni salvate per le aree esistenti risiedono nel database; la modifica di `areadefaults.inc.php` modifica le impostazioni predefinite solo per le nuove aree. In modalità multisito, conferma il sito selezionato e la sua configurazione. Infine, cancella o riavvia la memorizzazione nella cache del codice operativo PHP, ove applicabile.

Vedi [config.inc.php in modo approfondito](../admin-guide/config-file.md) e [Risoluzione dei problemi](../operations/troubleshooting.md).

## Accedi e LDAP

### Come posso richiedere agli utenti di accedere prima di visualizzare il calendario?

Imposta:

```php
$auth['deny_public_access'] = true;
```

Prova la visualizzazione senza accesso in una finestra del browser privata. Questa impostazione blocca l'accesso al calendario pubblico; non sceglie né configura il backend di autenticazione. Vedi [numero n. 3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) e [Utenti e permessi](../admin-guide/users-and-permissions.md).

### Perché MRBS dice che manca l'estensione PHP LDAP?

Installa o abilita l'estensione LDAP per il runtime PHP utilizzato dal server web, quindi riavviare il runtime. La riga di comando PHP e il server web PHP possono caricare file `php.ini` diversi, quindi verifica il runtime web anziché fare affidamento solo su `php -m`. Il nome esatto del pacchetto e il comando di riavvio dipendono dal sistema operativo e dall'installazione di PHP.

Vedi [numero 1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) e [LDAP autenticazione](../authentication/ldap.md).

### Come posso trovare il DN di base LDAP corretto e il DN utente?

Non dedurre l'albero delle directory dal nome di un'organizzazione. Interrogalo con un client LDAP come `ldapsearch`, utilizzando lo stesso server, modalità TLS, DN di base, identità di ricerca e attributo nome utente che utilizzerà MRBS. Active Directory utilizza comunemente `sAMAccountName`; OpenLDAP utilizza comunemente `uid`, ma lo schema della directory è autorevole.

Testare l'identità di ricerca separatamente dal collegamento dell'utente finale e non pubblicare mai le password di collegamento. Un DN sbagliato era la causa principale di [numero 1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083).

### Come è possibile limitare l'accesso LDAP a un gruppo?

Utilizza `$ldap_filter` per decidere a quale directory gli utenti possono accedere MRBS. Per un layout Active Directory in cui l'appartenenza è archiviata nell'oggetto utente, un filtro può corrispondere a `memberof`. Per un layout in stile OpenLDAP in cui l'appartenenza è memorizzata sugli oggetti del gruppo, configurare `$ldap_filter_base_dn`, `$ldap_filter_user_attr` e un `$ldap_filter` appropriato.

Utilizza il DN esatto e i nomi degli attributi dalla directory, verifica un account consentito e uno rifiutato e conferma il comportamento dei gruppi nidificati. Questi filtri di accesso sono separati da `$ldap_admin_group_dn`, che identifica gli amministratori MRBS. Vedi [numero 2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) e [LDAP autenticazione](../authentication/ldap.md).

### LDAP il login funziona; perché l'utente non è un amministratore MRBS?

Quando è impostato `$ldap_admin_group_dn`, MRBS utilizza quel gruppo invece di `$auth['admin']`. Conferma:

- il DN completo del gruppo;
- `$ldap_group_member_attrib` — `memberof` per impostazione predefinita;
- che l'identità di ricerca LDAP possa leggere gli attributi di appartenenza dell'utente; e
- se la directory restituisce l'appartenenza diretta o nidificata.

Abilita temporaneamente la diagnostica LDAP solo in un ambiente di test protetto e rimuovila in seguito. In [numero n. 3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943), l'identità di ricerca inizialmente non poteva leggere le informazioni del gruppo richieste.

### Perché LDAP può fallire dopo un aggiornamento MRBS anche se l'associazione della password funziona?

L'attuale MRBS potrebbe dover cercare il DN e gli attributi di un utente come il nome visualizzato o l'e-mail. Se la ricerca anonima non è disponibile, configura:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Assegna all'identità di ricerca solo le autorizzazioni di lettura necessarie. Mantieni la sua password fuori dalla root del documento e includila da un file di configurazione protetto. Vedi [numero n. 3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### È possibile eseguire la ricerca con MRBS in più di una directory LDAP?

Sì. Molte impostazioni LDAP, inclusi `$ldap_host`, `$ldap_port`, `$ldap_base_dn` e attributi di ricerca, possono essere array. Se un parametro LDAP con capacità di array è un array, ogni parametro con capacità di array deve avere lo stesso numero di elementi, uno per directory.

Testare l'accesso, la ricerca degli attributi, i filtri di accesso e la mappatura degli amministratori per ciascuna directory. Vedi [numero 3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) e la sezione LDAP in `systemdefaults.inc.php`.

## Prenotazioni, stanze e permessi

### Perché un campo di prenotazione personalizzato funziona per una prenotazione ma non funziona per una serie?

Ogni colonna di prenotazione personalizzata deve esistere in entrambe le tabelle `entry` e `repeat` con lo stesso nome, tipo, lunghezza, nullabilità e impostazione predefinita. Tratta entrambe le colonne come una modifica dello schema.

Vedi [numero 3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) e [Campi personalizzati](../admin-guide/custom-fields.md).

### La capienza della sala impedisce una prenotazione con troppi partecipanti?

No. Il valore della stanza `capacity` corrisponde ai metadati della stanza visualizzati da MRBS; non viene confrontato automaticamente con il conteggio dei partecipanti di una prenotazione. Se un sito deve applicare questa regola, aggiungi un campo personalizzato identico per il conteggio dei partecipanti a `entry` e `repeat`, quindi implementa e mantieni la convalida lato server. La sola convalida lato client non è sufficiente.

Se la registrazione è abilitata, la sua capacità di evento controlla la registrazione per quell'evento; non seleziona automaticamente una stanza di dimensioni adeguate. Vedi [numero 1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Aree e stanze](../admin-guide/areas-and-rooms.md) e [Campi personalizzati](../admin-guide/custom-fields.md).

### Un'area può utilizzare slot da 30 minuti al mattino e slot da 15 minuti successivamente?

Non attraverso la configurazione dell'area standard. Un'area ha una risoluzione temporale. Utilizza la minima risoluzione richiesta per l'intera giornata, oppure crea aree separate quando le risorse e il modello operativo lo consentono. Una risoluzione dipendente dal tempo richiede una personalizzazione del codice mantenuta.

Vedi [numero 4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Perché un creatore di prenotazioni non può vedere Modifica o Elimina?

Controlla la politica di prenotazione dell'area esistente tramite **Rooms**. I limiti e le regole di modifica anticipata/futura per le prenotazioni passate possono rimuovere tali azioni anche dal creatore. Conferma inoltre l'identità di accesso, la proprietà, lo stato di amministratore e se l'elemento è un'occorrenza o una serie.

La modifica di `areadefaults.inc.php` non aggiorna un'area esistente. Vedi [numero 3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) e [Politiche di prenotazione](../admin-guide/booking-policies.md).

### Le camere selezionate in una prenotazione multiroom sono collegate in modo permanente?

N. MRBS crea voci di prenotazione separate. Se uno viene successivamente modificato o eliminato, gli altri non costituiranno un gruppo collegato durevole. Non copiare un elenco generato di tutte le stanze selezionate in ogni descrizione a meno che il sito non mantenga tale elenco anche durante le operazioni di creazione, modifica ed eliminazione.

Vedi [numero 2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Posso aggiungere più livelli di accesso o assegnare a un ruolo personalizzato solo l'accesso ai rapporti?

Lo standard MRBS utilizza i livelli di accesso 0, 1 e 2. Ruoli numerici aggiuntivi e autorizzazioni specifiche della pagina richiedono la personalizzazione, i test e la revisione dell'autorizzazione locale dopo ogni aggiornamento. Una patch di un vecchio problema non è un'opzione di configurazione supportata.

Preferisci la delega di aree/stanze standard e i report pubblici con liste consentite ristrette laddove soddisfano i requisiti. Vedi [numero 3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) e [Utenti e permessi](../admin-guide/users-and-permissions.md).

## E-mail, lingua e ora

### Perché il debug della posta elettronica segnala "Nessun destinatario"?

Abilita almeno un ruolo di destinatario previsto:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Per la prima opzione, imposta `$mail_settings['recipients']`. Per gli amministratori di area e sala, mantenere i propri indirizzi e-mail in MRBS. LDAP gli utenti necessitano di un attributo email leggibile e correttamente mappato quando il booker viene avvisato. Quindi testa la creazione, la modifica e l'eliminazione degli eventi separatamente.

Vedi [numero n. 3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) e [Notifiche e-mail](../admin-guide/email.md).

### Quale valore dovrei usare per `$override_locale`?

Utilizza un tag di lingua BCP 47 come `en`, `en-GB`, `de`, `fr` o `es`, non una stringa locale del sistema operativo. Il server deve ancora disporre di dati locali adeguati. Sui sistemi simili a Unix, `locale -a` mostra le versioni locali installate.

Lascia vuoto `$override_locale` per utilizzare la selezione automatica MRBS. Vedi [numero 3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) e [Testi e traduzioni](../admin-guide/text-and-translations.md).

### Perché gli orari visualizzati sono sbagliati esattamente di un'ora?

Controlla, in ordine:

1. il fuso orario della stanza e dell'area;
2. il globale `$timezone`;
3. Pacchetto fuso orario e dati fuso orario di PHP;
4. il passaggio all'ora legale della data interessata; e
5. se il timestamp memorizzato o solo la sua visualizzazione è errata.

Utilizza un fuso orario IANA come `Europe/Berlin`, non un offset UTC fisso. I vecchi problemi menzionano soluzioni alternative di formattazione specifiche della versione; `$force_strftime` non è un'impostazione in MRBS 1.12.2 e non deve essere copiata da [numero 3967](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967). Vedi [Risoluzione dei problemi](../operations/troubleshooting.md).

### Come posso personalizzare o tradurre la pagina della Guida e il testo dell'interfaccia?

La pagina della Guida interna all'applicazione viene caricata da `web/site_faq/`. Ad esempio, lo spagnolo usa `site_faq_es.html`; impostare `$faqfilelang = 'es'` quando la lingua deve essere selezionata esplicitamente. Conserva un file tradotto completo per ciascuna lingua supportata.

Per brevi modifiche all'interfaccia, utilizza `$vocab_override[LANG][TOKEN]` in `config.inc.php` invece di modificare `web/lang/lang.*`. I campi del database personalizzati utilizzano token come `entry.catering`.

Vedi [numero 2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) e [Testi e traduzioni](../admin-guide/text-and-translations.md).

## Report, multisito e personalizzazione

### Come può un lavoro pianificato esportare un report o i dati di iCalendar?

I report GET non autenticati sono disabilitati per impostazione predefinita. Se le informazioni possono essere esposte in questo modo, abilitatele deliberatamente e limitatele con:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Utilizza una chiave non riconoscibile, una lista consentita di aree/stanze ristretta, HTTPS e uno scheduler protetto. Testare l'output esatto mentre si è disconnessi. L'URL di un report è effettivamente una credenziale e può diffondersi nei registri o nella cronologia.

Vedi [numero 3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) e [Ricerca e rapporti](../user-guide/search-and-reports.md).

### Più siti MRBS possono condividere un set di tabelle?

No, non se le loro prenotazioni e impostazioni devono essere separate. Ogni sito necessita delle proprie tabelle MRBS, in un database separato o con un `$db_tbl_prefix` univoco in un database condiviso. Il codice può essere condiviso, ma i set di tavoli non devono sovrapporsi.

Crea le tabelle di ogni sito con gli script dello schema MRBS e applica il suo prefisso in modo coerente. Vedi [numero n. 3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) e [Multisito](../operations/multisite.md).

### Ogni vista o tema richiesto è disponibile tramite la configurazione?

No. Richieste quali l'inserimento di testo aggiuntivo per la stanza in un particolare layout del calendario, il collegamento di prenotazioni altrimenti indipendenti, l'aggiunta di livelli di accesso o la sostituzione dell'architettura del tema potrebbero richiedere modifiche al codice. Prima di applicare una patch da un problema di supporto:

- verificare se 1.12.2 ha già un punto di impostazione o di estensione;
- mantenere la modifica al di fuori dei file generati e dei fornitori;
- aggiungere test per creazione, modifica, eliminazione, privacy e autorizzazioni; e
- registrare la personalizzazione per il prossimo aggiornamento.

Gli esempi includono [problema con visualizzazione personalizzata n. 2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) e [richiesta tematica n.22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).