# MRBS Notas de versão 1.14.2

[Atualizando](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sessões com cookies](../operations/upgrading.md#cookie-upgrade) · O MRBS ignora a antiga chave de assinatura publicamente conhecida e associa por predefinição as sessões com cookies ao endereço IP do cliente.
- Cada sessão com cookies mantém o seu próprio prazo de validade. Guardar a sessão já não acrescenta linhas a `variables`.
- [Multisite](../operations/multisite.md) · Indique um único nome de diretório em `site`. O MRBS devolve HTTP 403 para `.`, `..` ou nomes que contenham `/`, `\` ou um byte nulo.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Por predefinição, o MRBS oculta os nomes de utilizador, palavras-passe e chaves de reposição e de relatórios nos dados GET e POST do registo de erros.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importar um calendário por URL](../operations/upgrading.md#calendar-url) · Use o URL HTTP ou HTTPS final. O nome do anfitrião deve resolver-se apenas em endereços IP públicos e o servidor web deve conseguir ligar-se diretamente ao anfitrião. O MRBS não segue redirecionamentos.
- O MRBS bloqueia redirecionamentos para outros sites através de ligações de início de sessão manipuladas.
- Os administradores de utilizadores não podem editar contas com um nível de acesso superior ao seu.
- O MRBS verifica a permissão para editar a reserva original antes de enviar os detalhes por correio eletrónico. Se a transação for anulada, descarta as notificações pendentes.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · As mensagens de importação relativas a novas áreas, salas e contagens de eventos usam agora o MessageFormatter. A sintaxe de apóstrofos do ICU também funciona sem `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Esta versão corrige falhas de XSS nas mensagens de importação de calendários e na vista de impressão do DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- O método [`config`](../authentication/index.md) deixou de incluir contas de exemplo. Defina os seus utilizadores em `$auth['user']` no ficheiro `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Por predefinição, a autenticação [LDAP](../authentication/ldap.md) com palavra-passe exige LDAPS ou StartTLS. Se o StartTLS falhar, a ligação é sempre recusada.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- Por predefinição, o [POP3](../authentication/external.md#pop3) com USER/PASS exige uma ligação encriptada.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Por predefinição, o [SMTP](../admin-guide/email.md) com autenticação exige TLS. Se `$smtp_settings['secure']` estiver vazio, é utilizado STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Remova do diretório web todas as cópias antigas de `checklang.php`. Execute [`check_language.php`](../admin-guide/text-and-translations.md) numa cópia de teste. Só os administradores indicados em `$auth['check_language_users']` têm acesso.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Os limites de reserva, o número de inscritos e a reposição de palavras-passe passam a usar MessageFormatter. Os formatos antigos de `sprintf` em `$vocab_override` continuam a funcionar, mas geram um aviso de funcionalidade obsoleta ao receberem valores com nome.
- Guarde `$db_login` e `$db_password` num ficheiro fora da raiz web. Inclua-o em [`config.inc.php`](../admin-guide/config-file.md) através de um caminho absoluto.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Ao importar calendários, o MRBS codifica os nomes dos ficheiros antes de os apresentar para evitar XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Uma transação na base de dados impede que pedidos simultâneos reservem a mesma sala duas vezes à mesma hora.
- Ao alterar o tipo de reserva, o formulário volta a verificar a duração máxima. Defina separadamente as exceções para horas e períodos.
- Com PostgreSQL já é possível voltar a mudar o nome das salas. Os erros de área apresentam corretamente os carateres especiais. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Com `ext` e `nw`, passe os argumentos com espaços num array. As cadeias são divididas nos espaços em branco, mesmo entre aspas.
- Remova `$clipped`. A vista mensal continua a usar `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Preservar marcadores de substituição](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Com `db`, a reposição da palavra-passe exige o URL público completo em `$url_base`, incluindo protocolo, servidor e caminho. Caso contrário, a ligação fica oculta e os pedidos regressam ao início de sessão. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- A exportação CSV antepõe um apóstrofo aos textos que começam por `=`, `+`, `-`, `@`, `TAB`, `CR`. Os números não mudam. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Só os administradores de reservas podem pedir mais informações. Os utilizadores só podem enviar lembretes das suas próprias reservas. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
