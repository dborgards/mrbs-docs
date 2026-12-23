# Notas de versão do MRBS 1.14.2

[Atualização](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sessões com cookies](../operations/upgrading.md#cookie-upgrade) · O MRBS ignora a antiga chave de assinatura conhecida publicamente e, por padrão, vincula as sessões com cookies ao endereço IP do cliente.
- Cada sessão com cookies mantém seu próprio prazo de validade. Salvar a sessão não adiciona mais linhas a `variables`.
- [Multisite](../operations/multisite.md) · Informe um único nome de diretório em `site`. O MRBS retorna HTTP 403 para `.`, `..` ou nomes que contenham `/`, `\` ou um byte nulo.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Por padrão, o MRBS oculta nomes de usuário, senhas e chaves de redefinição e de relatórios nos dados GET e POST do log de erros.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importar um calendário por URL](../operations/upgrading.md#calendar-url) · Use a URL HTTP ou HTTPS final. O nome do host deve resolver apenas para endereços IP públicos e o servidor web precisa conseguir acessar o host diretamente. O MRBS não segue redirecionamentos.
- O MRBS bloqueia redirecionamentos para outros sites por meio de links de login manipulados.
- Os administradores de usuários não podem editar contas com nível de acesso superior ao seu.
- O MRBS verifica a permissão para editar a reserva original antes de enviar os detalhes por e-mail. Se a transação for revertida, descarta as notificações pendentes.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · As mensagens de importação sobre novas áreas, salas e contagens de eventos agora usam MessageFormatter. A sintaxe de apóstrofos do ICU também funciona sem `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Esta versão corrige vulnerabilidades de XSS nas mensagens de importação de calendários e na visualização de impressão do DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- O método [`config`](../authentication/index.md) não inclui mais contas de exemplo. Cadastre seus usuários em `$auth['user']` no arquivo `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Por padrão, a autenticação [LDAP](../authentication/ldap.md) com senha exige LDAPS ou StartTLS. Se o StartTLS falhar, a conexão será sempre recusada.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- Por padrão, o [POP3](../authentication/external.md#pop3) com USER/PASS exige uma conexão criptografada.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Por padrão, o [SMTP](../admin-guide/email.md) autenticado exige TLS. Se `$smtp_settings['secure']` estiver vazio, será usado STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Remova todas as cópias antigas de `checklang.php` do diretório web. Execute [`check_language.php`](../admin-guide/text-and-translations.md) em uma cópia de teste. Somente os administradores listados em `$auth['check_language_users']` têm acesso.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Os limites de reserva, a contagem de inscritos e a redefinição de senhas agora usam MessageFormatter. Os formatos antigos de `sprintf` em `$vocab_override` continuam funcionando, mas geram um aviso de descontinuação ao receber valores nomeados.
- Salve `$db_login` e `$db_password` em um arquivo fora da raiz web. Inclua esse arquivo em [`config.inc.php`](../admin-guide/config-file.md) usando um caminho absoluto.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Ao importar calendários, o MRBS codifica os nomes dos arquivos antes de exibi-los para evitar XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Uma transação no banco de dados impede que solicitações simultâneas façam reservas duplicadas para a mesma sala no mesmo horário.
- O formulário verifica novamente a duração máxima ao mudar o tipo de reserva. Configure as exceções de horários e períodos separadamente.
- Com PostgreSQL, é possível renomear salas novamente. As mensagens de erro de área exibem caracteres especiais corretamente. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Para `ext` e `nw`, passe os argumentos com espaços em um array. As strings são divididas nos espaços em branco mesmo entre aspas.
- Remova `$clipped`. A visualização mensal ainda usa `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Preservar marcadores de substituição](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Com `db`, para redefinir a senha, informe em `$url_base` a URL pública completa com protocolo, host e caminho. Caso contrário, o link fica oculto e as solicitações voltam à página de login. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- A exportação CSV adiciona um apóstrofo antes de textos que começam com `=`, `+`, `-`, `@`, `TAB`, `CR`. Os números não são alterados. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Somente administradores de reservas podem solicitar mais informações. Usuários comuns só podem enviar lembretes sobre as próprias reservas. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
