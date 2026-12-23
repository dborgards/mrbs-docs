# Versionsinformation för MRBS 1.14.2

[Uppgraderar](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sessioner med kakor](../operations/upgrading.md#cookie-upgrade) · MRBS ignorerar den gamla, allmänt kända signeringsnyckeln och kopplar som standard sessioner med kakor till klientens IP-adress.
- Varje session med kakor behåller sin egen förfallotid. När sessionen sparas läggs inga fler rader till i `variables`.
- [Multisite](../operations/multisite.md) · Ange ett enda katalognamn i `site`. MRBS svarar med HTTP 403 för `.`, `..` eller namn som innehåller `/`, `\` eller en nollbyte.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Som standard maskerar MRBS användarnamn, lösenord samt nycklar för lösenordsåterställning och rapporter i felloggens GET- och POST-data.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importera en kalender via URL](../operations/upgrading.md#calendar-url) · Använd den slutliga HTTP- eller HTTPS-adressen. Värdnamnet får bara peka på offentliga IP-adresser och webbservern måste kunna nå värden direkt. MRBS följer inte omdirigeringar.
- MRBS blockerar omdirigeringar till andra webbplatser via manipulerade inloggningslänkar.
- Användaradministratörer kan inte redigera konton med högre behörighetsnivå än sin egen.
- MRBS kontrollerar behörigheten att redigera den ursprungliga bokningen innan detaljer skickas med e-post. Om ändringen återställs tas väntande aviseringar bort.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Importmeddelanden om nya områden, rum och antal händelser använder nu MessageFormatter. ICU:s syntax för apostrofer fungerar även utan `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Den här versionen åtgärdar XSS-brister i meddelanden vid kalenderimport och i utskriftsvyn i DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metoden [`config`](../authentication/index.md) innehåller inte längre exempelkonton. Ange egna användare i `$auth['user']` i `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- [LDAP](../authentication/ldap.md)-inloggning med lösenord kräver som standard LDAPS eller StartTLS. Om StartTLS misslyckas avvisas anslutningen alltid.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) med USER/PASS kräver som standard en krypterad anslutning.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) med autentisering kräver som standard TLS. Om `$smtp_settings['secure']` är tomt används STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Ta bort gamla kopior av `checklang.php` från webbkatalogen. Kör [`check_language.php`](../admin-guide/text-and-translations.md) på en testkopia. Endast administratörer som finns med i `$auth['check_language_users']` har åtkomst.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Meddelanden om bokningsgränser, antal anmälda och lösenordsåterställning använder nu MessageFormatter. Äldre `sprintf`-mönster i `$vocab_override` fungerar fortfarande men ger en varning om föråldrad syntax vid namngivna värden.
- Spara `$db_login` och `$db_password` i en fil utanför webbrotkatalogen. Läs in filen i [`config.inc.php`](../admin-guide/config-file.md) med en absolut sökväg.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Vid kalenderimport kodar MRBS filnamnen före visning för att förhindra XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- En databastransaktion hindrar samtidiga förfrågningar från att dubbelboka samma rum vid samma tid.
- Formuläret kontrollerar maxlängden igen när bokningstypen ändras. Ange undantag separat för klockslag och perioder.
- Det går åter att byta namn på rum med PostgreSQL. Felmeddelanden för områden visar specialtecken korrekt. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- För `ext` och `nw` ska argument med mellanslag anges i en array. Strängar delas vid blanktecken även inom citattecken.
- Ta bort `$clipped`. Månadsvyn använder fortfarande `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Bevara ersättningsmarkörer](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Med `db` kräver lösenordsåterställning att `$url_base` innehåller den fullständiga offentliga webbadressen med protokoll, värd och sökväg. Annars döljs länken och förfrågningar går tillbaka till inloggningen. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV-exporten lägger till en apostrof före text som börjar med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tal ändras inte. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Endast bokningsadministratörer kan begära mer information. Vanliga användare kan bara skicka påminnelser om egna bokningar. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
