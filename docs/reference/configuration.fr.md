# Référence de configuration

Cette page associe les tâches courantes aux réglages de MRBS 1.12.2. Les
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

## E-mail

| Tâche | Réglage |
| --- | --- |
| Backend | `$mail_settings['admin_backend']` |
| Expéditeur | `$mail_settings['from']` |
| Destinataires par défaut | `$mail_settings['recipients']` |
| Événements de réservation | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Connexion SMTP | `$smtp_settings` |
| Joindre iCalendar | `$mail_settings['icalendar']` |

## Rapports et export

| Tâche | Réglage |
| --- | --- |
| Période par défaut | `$default_report_days` |
| Séparateurs et encodage CSV | `$csv_*` |
| Clés de rapports publics | `$report_keys_enabled`, `$report_keys` |
| Zones/salles publiques autorisées | `$report_open_areas`, `$report_open_rooms` |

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
