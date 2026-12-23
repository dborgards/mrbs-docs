# Riferimento alla configurazione

Questa pagina mappa le attività comuni al gruppo di impostazione pertinente in MRBS 1.14.2. I valori predefiniti autorevoli e i commenti dettagliati rimangono in `web/systemdefaults.inc.php` e `web/areadefaults.inc.php` dalla versione 1.14.2.

## Impostazioni principali

| Compito | Collocamento |
| --- | --- |
| Imposta il fuso orario di installazione | `$timezone` |
| Seleziona MySQL o PostgreSQL | `$dbsys` |
| Configurare l'accesso al database | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Modifica il prefisso della tabella | `$db_tbl_prefix` |
| Imposta il comportamento dell'URL di base | `$url_base` e relative impostazioni URL |
| Abilita multisito | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Reimpostazione della password](../authentication/database.md)

Con `db`, per reimpostare la password occorre indicare in `$url_base` l’URL pubblico completo di protocollo, host e percorso. Altrimenti il collegamento è nascosto e le richieste tornano alla pagina di accesso.

## Calendario e visualizzazione

| Compito | Collocamento |
| --- | --- |
| Visualizzazione predefinita | `$default_view` |
| Inizio settimana | `$weekstarts` |
| Giorni feriali lavorativi | `$weekdays` |
| Mini calendari | `$display_mincals` |
| Cronologia | `$show_timeline` |
| Formati di data e ora | `$datetime_formats` |
| Modalità chiosco | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Rimuovere `$clipped`. La vista mensile usa ancora `$clipped_month`.

## Autenticazione e accesso

| Compito | Collocamento |
| --- | --- |
| Seleziona l'autenticazione | `$auth["type"]` |
| Seleziona il metodo della sessione | `$auth["session"]` |
| Nega l'accesso senza disconnessione | `$auth['deny_public_access']` |
| Limita la prenotazione agli amministratori | `$auth['only_admin_can_book']` |
| Richiedere agli amministratori di rispettare la politica | `$auth['admin_must_obey_policies']` |
| Configura LDAP | `$ldap_*` impostazioni |
| Configura SAML | `$auth['saml']` impostazioni |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Reimpostazione della password | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

La prima richiesta dopo 24 ore aggiorna il profilo. L’intervallo 0 disattiva il controllo. Con il gestore interno di PHP, MRBS non cifra le sessioni.

## E-mail

| Compito | Collocamento |
| --- | --- |
| Seleziona il metodo di invio | `$mail_settings['admin_backend']` |
| Mittente | `$mail_settings['from']` |
| Destinatari predefiniti | `$mail_settings['recipients']` |
| Prenotazione eventi | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP connessione | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Allega iCalendar | `$mail_settings['icalendar']` |

## Rapporti ed esportazione

| Compito | Collocamento |
| --- | --- |
| Intervallo di report predefinito | `$default_report_days` |
| Separatori e codifica CSV | `$csv_*` impostazioni |
| Chiavi di rapporto pubbliche | `$report_keys_enabled`, `$report_keys` |
| Lista consentita per aree/sale pubbliche | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Impostazioni predefinite dell'area

`web/areadefaults.inc.php` contiene le impostazioni predefinite della nuova area per:

- modalità ora o periodo;
- delibera e orari di apertura;
- limiti di anticipo e durata;
- limiti di utilizzo;
- riservatezza;
- approvazione, promemoria e conferma;
- registrazione; e
- tipologie di prenotazione.

Configura le aree esistenti tramite l'interfaccia web.

[Politiche di prenotazione](../admin-guide/booking-policies.md) · `$exempt_types`
