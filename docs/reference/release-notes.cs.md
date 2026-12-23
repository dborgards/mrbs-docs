# Poznámky k vydání MRBS 1.14.2

[Aktualizace](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Relace s cookies](../operations/upgrading.md#cookie-upgrade) · MRBS ignoruje původní veřejně známý podpisový klíč a ve výchozím nastavení váže relace s cookies na IP adresu klienta.
- Každá relace s cookies si zachovává vlastní čas vypršení. Při ukládání relace už do tabulky `variables` nepřibývají další řádky.
- [Multisite](../operations/multisite.md) · Pro `site` zadejte název jediného adresáře. Pro `.`, `..` nebo názvy obsahující `/`, `\` či nulový bajt vrátí MRBS HTTP 403.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · MRBS ve výchozím nastavení maskuje v chybovém protokolu uživatelská jména, hesla a klíče pro obnovu hesla a sestavy v datech GET a POST.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Import kalendáře z URL](../operations/upgrading.md#calendar-url) · Použijte konečnou adresu URL s protokolem HTTP nebo HTTPS. Název hostitele musí odkazovat pouze na veřejné IP adresy a webový server se k němu musí připojit přímo. MRBS nesleduje přesměrování.
- MRBS blokuje přesměrování na jiné weby přes upravené přihlašovací odkazy.
- Správci uživatelů nemohou upravovat účty s vyšší úrovní přístupu, než mají sami.
- Před odesláním podrobností e-mailem ověří MRBS oprávnění upravit původní rezervaci. Při vrácení změny zahodí čekající oznámení.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Zprávy importu o nových oblastech, místnostech a počtech událostí nyní používají MessageFormatter. Syntaxe apostrofů ICU funguje i bez `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Tato verze opravuje chyby XSS ve zprávách při importu kalendáře a v tiskovém náhledu DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metoda [`config`](../authentication/index.md) už neobsahuje ukázkové účty. V souboru `config.inc.php` nastavte vlastní uživatele v `$auth['user']`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Přihlášení k [LDAP](../authentication/ldap.md) pomocí hesla ve výchozím nastavení vyžaduje LDAPS nebo StartTLS. Při selhání StartTLS se připojení vždy odmítne.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) s USER/PASS ve výchozím nastavení vyžaduje šifrované spojení.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) s ověřováním ve výchozím nastavení vyžaduje TLS. Je-li `$smtp_settings['secure']` prázdné, použije se STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Odstraňte z webového adresáře staré kopie `checklang.php`. Spusťte [`check_language.php`](../admin-guide/text-and-translations.md) na testovací kopii. Přístup mají jen správci uvedení v `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Zprávy o limitech rezervací, počtu přihlášených a obnovení hesla nyní používají MessageFormatter. Starší vzory `sprintf` v `$vocab_override` stále fungují, ale u pojmenovaných hodnot vyvolají upozornění na zastaralou syntaxi.
- Uložte `$db_login` a `$db_password` do souboru mimo kořenový adresář webu. Načtěte jej v [`config.inc.php`](../admin-guide/config-file.md) pomocí absolutní cesty.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Při importu kalendáře MRBS ošetří názvy souborů před zobrazením proti útokům XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Databázová transakce zabrání dvojí rezervaci stejné místnosti na stejný čas při souběžných požadavcích.
- Po změně typu rezervace formulář znovu ověří maximální délku. Výjimky pro čas a vyučovací hodiny nastavte zvlášť.
- V PostgreSQL lze opět přejmenovat místnost. Chyby oblasti zobrazují zvláštní znaky správně. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Pro `ext` a `nw` předejte argumenty s mezerami v poli. Řetězce se dělí podle bílých znaků i uvnitř uvozovek.
- Odstraňte `$clipped`. Měsíční zobrazení stále používá `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Zachování zástupných značek](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Pro obnovu hesla u `db` zadejte do `$url_base` úplnou veřejnou adresu URL včetně protokolu, hostitele a cesty. Jinak odkaz zmizí a žádosti se přesměrují na přihlášení. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Export CSV přidává před text začínající znakem `=`, `+`, `-`, `@`, `TAB`, `CR` apostrof. Čísla se nemění. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Další informace mohou vyžádat jen správci rezervací. Běžní uživatelé mohou připomenout jen vlastní rezervace. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
