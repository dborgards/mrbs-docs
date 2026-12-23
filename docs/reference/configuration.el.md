# Αναφορά διαμόρφωσης

Αυτή η σελίδα αντιστοιχίζει κοινές εργασίες στη σχετική ομάδα ρυθμίσεων στο MRBS 1.14.2. Οι έγκυρες προεπιλογές και τα λεπτομερή σχόλια παραμένουν στα `web/systemdefaults.inc.php` και `web/areadefaults.inc.php` από την έκδοση 1.14.2.

## Βασικές ρυθμίσεις

| Εργασία | Ρύθμιση |
| --- | --- |
| Ορίστε τη ζώνη ώρας εγκατάστασης | `$timezone` |
| Επιλέξτε MySQL ή PostgreSQL | `$dbsys` |
| Διαμόρφωση πρόσβασης στη βάση δεδομένων | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Αλλαγή προθέματος πίνακα | `$db_tbl_prefix` |
| Ορισμός βασικής συμπεριφοράς διεύθυνσης URL | `$url_base` και σχετικές ρυθμίσεις URL |
| Ενεργοποίηση πολλαπλών ιστότοπων | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Επαναφορά κωδικού πρόσβασης](../authentication/database.md)

Με `db`, η επαναφορά κωδικού απαιτεί στο `$url_base` πλήρες δημόσιο URL με πρωτόκολλο, όνομα διακομιστή και διαδρομή. Διαφορετικά ο σύνδεσμος κρύβεται και τα αιτήματα επιστρέφουν στη σύνδεση.

## Ημερολόγιο και οθόνη

| Εργασία | Ρύθμιση |
| --- | --- |
| Προεπιλεγμένη προβολή | `$default_view` |
| Έναρξη εβδομάδας | `$weekstarts` |
| Εργάσιμες καθημερινές | `$weekdays` |
| Μίνι ημερολόγια | `$display_mincals` |
| Χρονολόγιο | `$show_timeline` |
| Μορφές ημερομηνίας και ώρας | `$datetime_formats` |
| Λειτουργία περιπτέρου | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Αφαιρέστε το `$clipped`. Η μηνιαία προβολή εξακολουθεί να χρησιμοποιεί το `$clipped_month`.

## Έλεγχος ταυτότητας και πρόσβαση

| Εργασία | Ρύθμιση |
| --- | --- |
| Επιλέξτε έλεγχο ταυτότητας | `$auth["type"]` |
| Επιλέξτε μέθοδο συνεδρίας | `$auth["session"]` |
| Απαγόρευση πρόσβασης χωρίς σύνδεση | `$auth['deny_public_access']` |
| Περιορίστε την κράτηση στους διαχειριστές | `$auth['only_admin_can_book']` |
| Απαιτείται από τους διαχειριστές να υπακούουν στην πολιτική | `$auth['admin_must_obey_policies']` |
| Διαμόρφωση LDAP | Ρυθμίσεις `$ldap_*` |
| Διαμόρφωση SAML | Ρυθμίσεις `$auth['saml']` |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Επαναφορά κωδικού πρόσβασης | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Το πρώτο αίτημα μετά από 24 ώρες ανανεώνει το προφίλ. Το διάστημα 0 απενεργοποιεί την ανανέωση. Με τον εσωτερικό χειριστή PHP το MRBS δεν κρυπτογραφεί τις συνεδρίες.

## Email

| Εργασία | Ρύθμιση |
| --- | --- |
| Επιλογή μεθόδου αποστολής | `$mail_settings['admin_backend']` |
| Αποστολέας | `$mail_settings['from']` |
| Προεπιλεγμένοι παραλήπτες | `$mail_settings['recipients']` |
| Συμβάντα κρατήσεων | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP σύνδεση | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Επισυνάψτε το iCalendar | `$mail_settings['icalendar']` |

## Αναφορές και εξαγωγή

| Εργασία | Ρύθμιση |
| --- | --- |
| Προεπιλεγμένο εύρος αναφοράς | `$default_report_days` |
| Διαχωριστές CSV και κωδικοποίηση | Ρυθμίσεις `$csv_*` |
| Κλειδιά δημόσιας αναφοράς | `$report_keys_enabled`, `$report_keys` |
| Λίστα επιτρεπόμενων κοινόχρηστων χώρων/δωματίων | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Προεπιλογές περιοχής

Το `web/areadefaults.inc.php` περιέχει προεπιλογές νέας περιοχής για:

- λειτουργία βάσει ώρας ή χρονικών περιόδων·
- ανάλυση και ώρες λειτουργίας·
- όρια προκαταβολής και διάρκειας·
- όρια χρήσης·
- απόρρητο·
- έγκριση, υπενθυμίσεις και επιβεβαίωση·
- εγγραφή· και
- τύπους κρατήσεων.

Διαμορφώστε τις υπάρχουσες περιοχές μέσω της διεπαφής ιστού.

[Πολιτικές κρατήσεων](../admin-guide/booking-policies.md) · `$exempt_types`
