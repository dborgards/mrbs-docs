# Référence de configuration

Cette page associe les tâches courantes aux réglages de MRBS 1.14.2. Les
valeurs et commentaires de référence restent dans
`web/systemdefaults.inc.php` et `web/areadefaults.inc.php` de cette version.

## Réglages principaux

| Tâche | Réglage |
| --- | --- |
| Fuseau de l’installation | `$timezone` |
| MySQL ou PostgreSQL | `$dbsys` |
| Accès à la base | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Préfixe des tables | `$db_tbl_prefix` |
| Comportement de l’URL de base | `$url_base` et réglages URL associés |
| Activer multisite | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Réinitialisation du mot de passe](../authentication/database.md)

Avec `db`, la réinitialisation du mot de passe exige une URL publique complète
dans `$url_base`, avec protocole, hôte et chemin d’installation. Sinon le lien
disparaît et toute demande renvoie à la page de connexion.

## Calendrier et affichage

| Tâche | Réglage |
| --- | --- |
| Vue par défaut | `$default_view` |
| Premier jour de semaine | `$weekstarts` |
| Jours ouvrés | `$weekdays` |
| Mini-calendriers | `$display_mincals` |
| Ligne temporelle | `$show_timeline` |
| Formats date et heure | `$datetime_formats` |
| Mode kiosque | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Supprimer `$clipped`. La vue mensuelle utilise toujours `$clipped_month`.

## Authentification et accès

| Tâche | Réglage |
| --- | --- |
| Authentification | `$auth["type"]` |
| Méthode de session | `$auth["session"]` |
| Refuser l’accès déconnecté | `$auth['deny_public_access']` |
| Réserver la création aux admins | `$auth['only_admin_can_book']` |
| Imposer les règles aux admins | `$auth['admin_must_obey_policies']` |
| Configurer LDAP | `$ldap_*` |
| Configurer SAML | `$auth['saml']` |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Réinitialisation du mot de passe | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Par défaut, la première requête après 24 heures actualise le profil. Un intervalle
de 0 désactive ce contrôle. Avec le gestionnaire interne de PHP, MRBS ne chiffre
pas les sessions.

## E-mail

| Tâche | Réglage |
| --- | --- |
| Backend | `$mail_settings['admin_backend']` |
| Expéditeur | `$mail_settings['from']` |
| Destinataires par défaut | `$mail_settings['recipients']` |
| Événements de réservation | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Connexion SMTP | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Joindre iCalendar | `$mail_settings['icalendar']` |

## Rapports et export

| Tâche | Réglage |
| --- | --- |
| Période par défaut | `$default_report_days` |
| Séparateurs et encodage CSV | `$csv_*` |
| Clés de rapports publics | `$report_keys_enabled`, `$report_keys` |
| Zones/salles publiques autorisées | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Valeurs des nouvelles zones

`web/areadefaults.inc.php` définit :

- mode horaire ou périodes ;
- résolution et horaires ;
- préavis et durées ;
- limites d’utilisation ;
- confidentialité ;
- approbation, rappels et confirmation ;
- inscription ;
- types de réservation.

Configurer les zones existantes dans l’interface web.

[Règles de réservation](../admin-guide/booking-policies.md) · `$exempt_types`
