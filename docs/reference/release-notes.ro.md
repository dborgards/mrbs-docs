# Note de lansare pentru MRBS 1.14.2

[Actualizare](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sesiuni cu module cookie](../operations/upgrading.md#cookie-upgrade) · MRBS ignoră vechea cheie de semnare cunoscută public și asociază implicit sesiunile cu module cookie cu adresa IP a clientului.
- Fiecare sesiune cu module cookie își păstrează propriul termen de expirare. Salvarea sesiunii nu mai adaugă rânduri în tabelul `variables`.
- [Multisite](../operations/multisite.md) · Indicați un singur nume de director pentru `site`. MRBS returnează HTTP 403 pentru `.`, `..` sau nume care conțin `/`, `\` ori un octet nul.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · În mod implicit, MRBS maschează numele de utilizator, parolele și cheile de resetare a parolelor și de acces la rapoarte din datele GET și POST în jurnalul de erori.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importul unui calendar prin URL](../operations/upgrading.md#calendar-url) · Folosiți adresa URL finală HTTP sau HTTPS. Numele gazdei trebuie să indice exclusiv adrese IP publice, iar serverul web trebuie să poată contacta direct gazda. MRBS nu urmează redirecționările.
- MRBS blochează redirecționările către alte site-uri prin linkuri de autentificare modificate.
- Administratorii de utilizatori nu pot edita conturi cu nivel de acces mai mare decât al lor.
- MRBS verifică dreptul de a modifica rezervarea inițială înainte de a trimite detalii prin e-mail. Dacă modificarea este anulată, elimină notificările în așteptare.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Mesajele de import despre zone și săli noi și numărul de evenimente folosesc acum MessageFormatter. Sintaxa ICU pentru apostrofuri funcționează și fără `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Această versiune remediază vulnerabilități XSS în mesajele de import al calendarelor și în vizualizarea pentru imprimare din DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metoda [`config`](../authentication/index.md) nu mai include conturi de exemplu. Definiți utilizatorii proprii în `$auth['user']` din fișierul `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Autentificarea [LDAP](../authentication/ldap.md) cu parolă necesită implicit LDAPS sau StartTLS. Dacă StartTLS eșuează, conexiunea este întotdeauna respinsă.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) cu USER/PASS necesită implicit o conexiune criptată.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) cu autentificare necesită implicit TLS. Dacă `$smtp_settings['secure']` este gol, se utilizează STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Ștergeți toate copiile vechi ale fișierului `checklang.php` din directorul web. Rulați [`check_language.php`](../admin-guide/text-and-translations.md) pe o copie de test. Numai administratorii enumerați în `$auth['check_language_users']` au acces.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Mesajele despre limitele rezervărilor, numărul de înscriși și resetarea parolei folosesc acum MessageFormatter. Formatele vechi `sprintf` din `$vocab_override` funcționează în continuare, dar la primirea unor valori denumite apare un avertisment privind sintaxa învechită.
- Salvați `$db_login` și `$db_password` într-un fișier din afara directorului rădăcină al site-ului. Includeți-l în [`config.inc.php`](../admin-guide/config-file.md) folosind o cale absolută.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- La importul calendarului, MRBS codifică numele fișierelor înainte de afișare pentru a preveni XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- O tranzacție împiedică cererile simultane să rezerve aceeași sală de două ori la aceeași oră.
- Formularul verifică din nou durata maximă când se schimbă tipul rezervării. Configurați separat excepțiile pentru ore și perioade.
- Redenumirea sălilor funcționează din nou în PostgreSQL. Erorile de zonă afișează corect caracterele speciale. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Pentru `ext` și `nw`, transmiteți argumentele cu spații într-un tablou. Șirurile sunt separate la spații chiar și între ghilimele.
- Eliminați `$clipped`. Vizualizarea lunară folosește în continuare `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Păstrați markerii de înlocuire](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Pentru `db`, resetarea parolei necesită în `$url_base` adresa URL publică completă, cu protocol, gazdă și cale. Altfel, linkul este ascuns, iar cererile revin la autentificare. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Exportul CSV adaugă un apostrof înaintea textelor care încep cu `=`, `+`, `-`, `@`, `TAB`, `CR`. Numerele nu se schimbă. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Doar administratorii rezervărilor pot cere informații suplimentare. Utilizatorii obișnuiți pot trimite mementouri doar pentru rezervările proprii. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
