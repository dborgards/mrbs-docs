# Note di rilascio di MRBS 1.14.2

[Aggiornamento](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sessioni con cookie](../operations/upgrading.md#cookie-upgrade) · MRBS ignora la vecchia chiave di firma nota a tutti e associa per impostazione predefinita le sessioni con cookie all’indirizzo IP del client.
- Ogni sessione con cookie mantiene la propria scadenza. Il salvataggio non aggiunge più righe a `variables`.
- [Multisite](../operations/multisite.md) · Indicare un solo nome di directory per `site`. MRBS restituisce HTTP 403 per `.`, `..` o nomi che contengono `/`, `\` o un byte nullo.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Per impostazione predefinita, MRBS maschera nomi utente, password e chiavi di reimpostazione e dei report nei dati GET e POST del registro degli errori.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importare un calendario tramite URL](../operations/upgrading.md#calendar-url) · Usare l’URL HTTP o HTTPS finale. Il nome host deve risolversi solo in indirizzi IP pubblici e il server web deve poter raggiungere direttamente l’host. MRBS non segue i reindirizzamenti.
- MRBS blocca i reindirizzamenti verso altri siti tramite link di accesso manipolati.
- Gli amministratori degli utenti non possono modificare account con un livello di accesso superiore al proprio.
- MRBS verifica il diritto di modificare la prenotazione originale prima di inviarne i dettagli per email. Se la transazione viene annullata, elimina le notifiche in coda.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · I messaggi di importazione per nuove aree, sale e conteggi degli eventi ora usano MessageFormatter. La sintassi ICU degli apostrofi funziona anche senza `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Questa versione corregge vulnerabilità XSS nei messaggi di importazione dei calendari e nella vista di stampa di DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Il metodo [`config`](../authentication/index.md) non include più account di esempio. Definisci i tuoi utenti in `$auth['user']` nel file `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Per impostazione predefinita, l’autenticazione [LDAP](../authentication/ldap.md) con password richiede LDAPS o StartTLS. Se StartTLS fallisce, la connessione viene sempre rifiutata.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- Per impostazione predefinita, [POP3](../authentication/external.md#pop3) con USER/PASS richiede una connessione cifrata.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) con autenticazione richiede TLS per impostazione predefinita. Se `$smtp_settings['secure']` è vuoto, viene usato STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Rimuovi dalla directory web le vecchie copie di `checklang.php`. Esegui [`check_language.php`](../admin-guide/text-and-translations.md) su una copia di prova. Solo gli amministratori elencati in `$auth['check_language_users']` possono accedervi.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- I limiti di prenotazione, il numero di iscritti e la reimpostazione delle password ora usano MessageFormatter. I vecchi formati `sprintf` in `$vocab_override` funzionano ancora, ma con valori denominati generano un avviso di deprecazione.
- Salva `$db_login` e `$db_password` in un file esterno alla radice web. Includilo in [`config.inc.php`](../admin-guide/config-file.md) con un percorso assoluto.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Durante l’importazione di calendari, MRBS codifica i nomi dei file prima di visualizzarli per prevenire attacchi XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Una transazione impedisce a richieste simultanee di prenotare due volte la stessa sala alla stessa ora.
- Quando cambia il tipo di prenotazione, il modulo ricontrolla la durata massima. Impostare separatamente le eccezioni per orari e periodi.
- Con PostgreSQL si possono di nuovo rinominare le sale. Gli errori delle aree mostrano correttamente i caratteri speciali. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Con `ext` e `nw` passare gli argomenti contenenti spazi in un array. Le stringhe vengono divise in corrispondenza degli spazi anche tra virgolette.
- Rimuovere `$clipped`. La vista mensile usa ancora `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Mantenere i segnaposto di formattazione](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Con `db`, per reimpostare la password occorre indicare in `$url_base` l’URL pubblico completo di protocollo, host e percorso. Altrimenti il collegamento è nascosto e le richieste tornano alla pagina di accesso. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- L’esportazione CSV antepone un apostrofo ai testi che iniziano con `=`, `+`, `-`, `@`, `TAB`, `CR`. I valori numerici restano invariati. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Solo gli amministratori delle prenotazioni possono richiedere maggiori informazioni. Gli utenti possono inviare promemoria solo per le proprie prenotazioni. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
