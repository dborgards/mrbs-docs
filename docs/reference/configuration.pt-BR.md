# Referência de configuração

Esta página mapeia tarefas comuns para o grupo de configurações relevante em MRBS 1.12.2. Os padrões oficiais e comentários detalhados permanecem em `web/systemdefaults.inc.php` e `web/areadefaults.inc.php` da versão 1.12.2.

## Configurações principais

| Tarefa | Configuração |
| --- | --- |
| Defina o fuso horário de instalação | `$timezone` |
| Selecione MySQL ou PostgreSQL | `$dbsys` |
| Configurar o acesso ao banco de dados | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Alterar prefixo da tabela | `$db_tbl_prefix` |
| Definir comportamento do URL base | `$url_base` e configurações de URL relacionadas |
| Habilitar multisite | `$multisite` |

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

## Autenticação e acesso

| Tarefa | Configuração |
| --- | --- |
| Selecione autenticação | `$auth["type"]` |
| Selecione o método de sessão | `$auth["session"]` |
| Negar acesso desconectado | `$auth['deny_public_access']` |
| Restringir a reserva aos administradores | `$auth['only_admin_can_book']` |
| Exigir que os administradores obedeçam à política | `$auth['admin_must_obey_policies']` |
| Configurar LDAP | `$ldap_*` configurações |
| Configurar SAML | `$auth['saml']` configurações |

## E-mail

| Tarefa | Configuração |
| --- | --- |
| Selecione o método de envio | `$mail_settings['admin_backend']` |
| Remetente | `$mail_settings['from']` |
| Destinatários padrão | `$mail_settings['recipients']` |
| Reserva de eventos | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP conexão | `$smtp_settings` |
| Anexar iCalendar | `$mail_settings['icalendar']` |

## Relatórios e exportação

| Tarefa | Configuração |
| --- | --- |
| Intervalo de relatório padrão | `$default_report_days` |
| Separadores e codificação CSV | `$csv_*` configurações |
| Chaves de relatório público | `$report_keys_enabled`, `$report_keys` |
| Lista de permissões de áreas/salas públicos | `$report_open_areas`, `$report_open_rooms` |

## Padrões de área

`web/areadefaults.inc.php` contém padrões de nova área para:

- modo de tempo ou período;
- resolução e horário de funcionamento;
- limites de antecedência e duração;
- limites de uso;
- privacidade;
- aprovação, lembretes e confirmação;
- registro; e
- tipos de reserva.

Configure áreas existentes através da interface web.
