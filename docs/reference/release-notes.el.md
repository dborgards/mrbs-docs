# Σημειώσεις έκδοσης MRBS 1.13.3

[Αναβάθμιση](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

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
