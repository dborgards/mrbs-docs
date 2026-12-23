# Referência de configuração

Esta página mapeia as tarefas comuns para o grupo de definições relevante em MRBS 1.14.2. As normas oficiais e os comentários detalhados mantêm-se em `web/systemdefaults.inc.php` e `web/areadefaults.inc.php` da versão 1.14.2.

## Configurações principais

| Tarefa | Configuração |
| --- | --- |
| Defina o fuso horário de instalação | `$timezone` |
| Selecione MySQL ou PostgreSQL | `$dbsys` |
| Configurar o acesso à base de dados | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Alterar prefixo da tabela | `$db_tbl_prefix` |
| Definir o comportamento do URL base | `$url_base` e definições de URL relacionadas |
| Ativar multisite | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Redefinição de palavra-passe](../authentication/database.md)

Com `db`, a reposição da palavra-passe exige o URL público completo em `$url_base`, incluindo protocolo, servidor e caminho. Caso contrário, a ligação fica oculta e os pedidos regressam ao início de sessão.

## Calendário e exibição

| Tarefa | Configuração |
| --- | --- |
| Visualização padrão | `$default_view` |
| Início da semana | `$weekstarts` |
| Dias de semana úteis | `$weekdays` |
| Minicalendários | `$display_mincals` |
| Linha do tempo | `$show_timeline` |
| Formatos de data e hora | `$datetime_formats` |
| Modo quiosque | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Remova `$clipped`. A vista mensal continua a usar `$clipped_month`.

## Autenticação e acesso

| Tarefa | Configuração |
| --- | --- |
| Selecione autenticação | `$auth["type"]` |
| Selecione o método de sessão | `$auth["session"]` |
| Negar acesso desligado | `$auth['deny_public_access']` |
| Restringir a reserva aos administradores | `$auth['only_admin_can_book']` |
| Exigir que os administradores obedeçam à política | `$auth['admin_must_obey_policies']` |
| Configurar LDAP | `$ldap_*` definições |
| Configurar SAML | `$auth['saml']` definições |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Redefinição de palavra-passe | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

O primeiro pedido após 24 horas atualiza o perfil. O intervalo 0 desativa a verificação. Com o gestor interno do PHP, o MRBS não cifra os dados das sessões.

## E-mail

| Tarefa | Configuração |
| --- | --- |
| Selecione o método de envio | `$mail_settings['admin_backend']` |
| Remetente | `$mail_settings['from']` |
| Destinatários padrão | `$mail_settings['recipients']` |
| Reserva de eventos | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP ligação | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Anexar iCalendar | `$mail_settings['icalendar']` |

## Relatórios e exportação

| Tarefa | Configuração |
| --- | --- |
| Intervalo de relatório padrão | `$default_report_days` |
| Separadores e codificação CSV | `$csv_*` definições |
| Chaves de relatório público | `$report_keys_enabled`, `$report_keys` |
| Lista de permissões de áreas/salas públicos | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Padrões de área

`web/areadefaults.inc.php` contém as normas de nova área para:

- modo de tempo ou período;
- resolução e horário de funcionamento;
- limites de antecedência e duração;
- limites de utilização;
- privacidade;
- aprovação, lembretes e confirmação;
- registo; e
- tipos de reserva.

Configure áreas existentes através da interface web.

[Políticas de reserva](../admin-guide/booking-policies.md) · `$exempt_types`
