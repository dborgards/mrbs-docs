# Notes de la versió MRBS 1.14.2

[Actualització](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sessions amb galetes](../operations/upgrading.md#cookie-upgrade) · MRBS ignora l’antiga clau de signatura coneguda per tothom i vincula per defecte les sessions amb galetes a l’adreça IP del client.
- Cada sessió amb galetes conserva la seva pròpia caducitat. Desar-la ja no afegeix files a `variables`.
- [Multisite](../operations/multisite.md) · Indiqueu un sol nom de directori a `site`. MRBS retorna HTTP 403 per a `.`, `..` o noms que continguin `/`, `\` o un byte nul.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Per defecte, MRBS oculta els noms d’usuari, les contrasenyes i les claus de restabliment i d’informes a les dades GET i POST del registre d’errors.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importar un calendari per URL](../operations/upgrading.md#calendar-url) · Feu servir l’URL HTTP o HTTPS final. El nom de l’amfitrió s’ha de resoldre només en adreces IP públiques i el servidor web s’hi ha de poder connectar directament. MRBS no segueix redireccions.
- MRBS bloqueja les redireccions a altres llocs mitjançant enllaços d’inici de sessió manipulats.
- Els administradors d’usuaris no poden editar comptes amb un nivell d’accés superior al seu.
- MRBS comprova el permís per editar la reserva original abans d’enviar-ne detalls per correu. Si es desfà l’operació, descarta les notificacions pendents.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Els missatges d’importació sobre àrees i sales noves i el nombre d’esdeveniments ara fan servir MessageFormatter. La sintaxi d’apòstrofs d’ICU també funciona sense `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Aquesta versió corregeix vulnerabilitats XSS als missatges d’importació de calendaris i a la vista d’impressió de DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- El mètode [`config`](../authentication/index.md) ja no inclou comptes d’exemple. Definiu els vostres usuaris a `$auth['user']` dins de `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Per defecte, l’autenticació [LDAP](../authentication/ldap.md) amb contrasenya requereix LDAPS o StartTLS. Si falla StartTLS, sempre es rebutja la connexió.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) amb USER/PASS requereix per defecte una connexió xifrada.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) amb autenticació requereix TLS per defecte. Si `$smtp_settings['secure']` és buit, s’utilitza STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Elimineu qualsevol còpia antiga de `checklang.php` del directori web. Executeu [`check_language.php`](../admin-guide/text-and-translations.md) en una còpia de prova. Només hi poden accedir els administradors inclosos a `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Els límits de reserva, el recompte d’inscrits i el restabliment de contrasenyes ara fan servir MessageFormatter. Els formats antics de `sprintf` a `$vocab_override` encara funcionen, però generen un avís d’obsolescència amb valors amb nom.
- Deseu `$db_login` i `$db_password` en un fitxer fora de l’arrel web. Incloeu-lo a [`config.inc.php`](../admin-guide/config-file.md) amb un camí absolut.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- En importar calendaris, MRBS escapa els noms dels fitxers abans de mostrar-los per evitar atacs XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Una transacció evita que dues sol·licituds simultànies reservin la mateixa sala a la mateixa hora.
- El formulari torna a comprovar la durada màxima quan canvia el tipus de reserva. Definiu les excepcions per separat per a hores i períodes.
- Es poden tornar a canviar els noms de les sales amb PostgreSQL. Els errors d’àrea mostren bé els caràcters especials. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Amb `ext` i `nw`, passeu els arguments amb espais en una matriu. Les cadenes es divideixen pels espais en blanc, fins i tot entre cometes.
- Suprimiu `$clipped`. La vista mensual encara fa servir `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Conservar els marcadors de substitució](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Amb `db`, restablir la contrasenya requereix l’URL públic complet a `$url_base`, amb protocol, servidor i camí. Si falta, s’amaga l’enllaç i les sol·licituds tornen a l’inici de sessió. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- En exportar a CSV, s’afegeix un apòstrof davant dels textos que comencen per `=`, `+`, `-`, `@`, `TAB`, `CR`. Els números no canvien. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Només els administradors de reserves poden demanar més informació. Els usuaris només poden enviar recordatoris de les seves pròpies reserves. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
