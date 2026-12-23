# Σημειώσεις έκδοσης MRBS 1.14.2

[Αναβάθμιση](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Συνεδρίες με cookie](../operations/upgrading.md#cookie-upgrade) · Το MRBS αγνοεί το παλιό, δημοσίως γνωστό κλειδί υπογραφής και συνδέει από προεπιλογή τις συνεδρίες με cookie με τη διεύθυνση IP του πελάτη.
- Κάθε συνεδρία με cookie διατηρεί τη δική της ώρα λήξης. Η αποθήκευση της συνεδρίας δεν προσθέτει πλέον γραμμές στον πίνακα `variables`.
- [Multisite](../operations/multisite.md) · Για το `site` δώστε το όνομα ενός μόνο καταλόγου. Το MRBS επιστρέφει HTTP 403 για `.`, `..` ή ονόματα με `/`, `\` ή μηδενικό byte.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Από προεπιλογή, το MRBS αποκρύπτει ονόματα χρηστών, κωδικούς πρόσβασης και κλειδιά επαναφοράς κωδικού και αναφορών στα δεδομένα GET και POST του αρχείου καταγραφής σφαλμάτων.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Εισαγωγή ημερολογίου μέσω URL](../operations/upgrading.md#calendar-url) · Χρησιμοποιήστε το τελικό URL HTTP ή HTTPS. Το όνομα του υπολογιστή πρέπει να αντιστοιχεί μόνο σε δημόσιες διευθύνσεις IP και ο διακομιστής ιστού να έχει άμεση πρόσβαση σε αυτόν. Το MRBS δεν ακολουθεί ανακατευθύνσεις.
- Το MRBS αποκλείει τις ανακατευθύνσεις σε άλλους ιστότοπους μέσω παραποιημένων συνδέσμων σύνδεσης.
- Οι διαχειριστές χρηστών δεν μπορούν να επεξεργαστούν λογαριασμούς με υψηλότερο επίπεδο πρόσβασης από το δικό τους.
- Το MRBS ελέγχει το δικαίωμα επεξεργασίας της αρχικής κράτησης πριν στείλει λεπτομέρειες μέσω email. Αν η αλλαγή αναιρεθεί, διαγράφει τις ειδοποιήσεις σε αναμονή.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Τα μηνύματα εισαγωγής για νέες περιοχές, αίθουσες και πλήθος συμβάντων χρησιμοποιούν πλέον το MessageFormatter. Η σύνταξη αποστρόφων του ICU λειτουργεί και χωρίς `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Η έκδοση διορθώνει ευπάθειες XSS στα μηνύματα εισαγωγής ημερολογίου και στην προβολή εκτύπωσης του DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Η μέθοδος [`config`](../authentication/index.md) δεν περιλαμβάνει πλέον ενδεικτικούς λογαριασμούς. Ορίστε τους δικούς σας χρήστες στο `$auth['user']` του αρχείου `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Η σύνδεση [LDAP](../authentication/ldap.md) με κωδικό πρόσβασης απαιτεί από προεπιλογή LDAPS ή StartTLS. Αν αποτύχει το StartTLS, η σύνδεση απορρίπτεται πάντα.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- Το [POP3](../authentication/external.md#pop3) με USER/PASS απαιτεί από προεπιλογή κρυπτογραφημένη σύνδεση.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Το [SMTP](../admin-guide/email.md) με έλεγχο ταυτότητας απαιτεί από προεπιλογή TLS. Αν το `$smtp_settings['secure']` είναι κενό, χρησιμοποιείται STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Αφαιρέστε όλα τα παλιά αντίγραφα του `checklang.php` από τον κατάλογο του ιστοτόπου. Εκτελέστε το [`check_language.php`](../admin-guide/text-and-translations.md) σε δοκιμαστικό αντίγραφο. Πρόσβαση έχουν μόνο οι διαχειριστές που αναφέρονται στο `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Τα μηνύματα για όρια κρατήσεων, αριθμό εγγεγραμμένων και επαναφορά κωδικού χρησιμοποιούν πλέον MessageFormatter. Τα παλιά πρότυπα `sprintf` στο `$vocab_override` εξακολουθούν να λειτουργούν, αλλά με ονομαστικές τιμές εμφανίζουν προειδοποίηση για παρωχημένη σύνταξη.
- Αποθηκεύστε τα `$db_login` και `$db_password` σε αρχείο εκτός του ριζικού καταλόγου του ιστοτόπου. Συμπεριλάβετέ το στο [`config.inc.php`](../admin-guide/config-file.md) με απόλυτη διαδρομή.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Κατά την εισαγωγή ημερολογίου το MRBS κωδικοποιεί τα ονόματα αρχείων πριν από την εμφάνιση για προστασία από XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Μια συναλλαγή στη βάση αποτρέπει διπλή κράτηση της ίδιας αίθουσας την ίδια ώρα από ταυτόχρονα αιτήματα.
- Η φόρμα ελέγχει ξανά τη μέγιστη διάρκεια όταν αλλάζει ο τύπος κράτησης. Ορίστε ξεχωριστές εξαιρέσεις για ώρες και περιόδους.
- Η μετονομασία αίθουσας λειτουργεί ξανά με PostgreSQL. Τα σφάλματα περιοχής εμφανίζουν σωστά τους ειδικούς χαρακτήρες. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Για `ext` και `nw` δώστε τα ορίσματα με κενά σε πίνακα. Οι συμβολοσειρές χωρίζονται στα κενά ακόμη και μέσα σε εισαγωγικά.
- Αφαιρέστε το `$clipped`. Η μηνιαία προβολή εξακολουθεί να χρησιμοποιεί το `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Διατηρήστε τους δείκτες αντικατάστασης](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Με `db`, η επαναφορά κωδικού απαιτεί στο `$url_base` πλήρες δημόσιο URL με πρωτόκολλο, όνομα διακομιστή και διαδρομή. Διαφορετικά ο σύνδεσμος κρύβεται και τα αιτήματα επιστρέφουν στη σύνδεση. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Η εξαγωγή CSV προσθέτει απόστροφο πριν από κείμενο που αρχίζει με `=`, `+`, `-`, `@`, `TAB`, `CR`. Οι αριθμοί δεν αλλάζουν. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Μόνο οι διαχειριστές κρατήσεων μπορούν να ζητήσουν πληροφορίες. Οι χρήστες στέλνουν υπενθυμίσεις μόνο για δικές τους κρατήσεις. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
