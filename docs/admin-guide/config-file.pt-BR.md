# `config.inc.php` em profundidade

`web/config.inc.php` é o arquivo de configuração de propriedade da instalação para MRBS. Ele contém comportamento específico do site e geralmente contém segredos. Trate-o como uma configuração de produção, não como um arquivo de origem do aplicativo.

## Crie o arquivo

MRBS envia `web/config.inc.php-sample`, mas deliberadamente não envia um `config.inc.php` ativo.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Comece com a amostra da mesma versão MRBS. Não carregue uma amostra antiga inalterada.

## Como a configuração é carregada

O bootstrap compartilhado carrega a configuração nesta ordem:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. validação interna e tratamento de compatibilidade

As atribuições posteriores substituem as anteriores. É por isso que um `config.inc.php` curto pode substituir os padrões do aplicativo sem modificar os arquivos de versão.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Os valores de área já armazenados no banco de dados são editados através de **Salas**. Alterar `areadefaults.inc.php` ou substituir `config.inc.php` não reescreve as áreas existentes.

## Sintaxe PHP

A configuração é executável PHP. Toda instrução termina com ponto e vírgula. Strings podem usar aspas simples ou duplas:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Use booleanos PHP reais, não strings:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Matrizes podem usar a sintaxe PHP suportada:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Não adicione uma tag de fechamento `?>`. Pode introduzir saída acidental e quebrar cabeçalhos ou cookies.

## Configurações mínimas

Um novo site normalmente precisa de um fuso horário da sala e de uma conexão com o banco de dados:

```php
$timezone = 'Europe/Berlin';

$url_base = "https://example.org/mrbs";
$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

Salve `$db_login` e `$db_password` em um arquivo fora da raiz web. Inclua esse arquivo em [`config.inc.php`](../getting-started/installation.md) usando um caminho absoluto.

Use o fuso horário onde as salas estão localizadas. Pode ser diferente do fuso horário do servidor.

## Configuração do banco de dados

### Selecione o banco de dados

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

ou:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Comportamento de conexão

`localhost` pode selecionar um soquete Unix dependendo do driver. Use `127.0.0.1` para forçar o TCP para MySQL. Uma porta não padrão pode ser especificada separadamente:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL instalações com vários esquemas podem definir:

```php
$db_schema = 'public';
```

O prefixo da tabela deve corresponder ao esquema instalado:

```php
$db_tbl_prefix = 'mrbs_';
```

As conexões persistentes estão desabilitadas por padrão. Habilite-os somente após mensurar uma necessidade real e entender sua interação com transações e bloqueios.

## Configurações de URL e proxy reverso

Com `db`, para redefinir a senha, informe em `$url_base` a URL pública completa com protocolo, host e caminho. Caso contrário, o link fica oculto e as solicitações voltam à página de login.

MRBS geralmente deriva seu URL da solicitação. Quando um proxy reverso, prefixo de caminho ou configuração incomum de host virtual tornar isso não confiável, copie as configurações de URL relevantes de `systemdefaults.inc.php` e defina uma base pública explícita.

A URL externa deve usar o esquema e o host vistos pelos usuários. Configure o proxy para passar informações de esquema e host confiáveis ​​e rejeitar cabeçalhos de host não confiáveis.

Após alterar o comportamento do URL, teste:

- redireciona após login;
- links em e-mail;
- URLs do iCalendar;
- links de saída do quiosque;
- links multisite; e
- Redirecionamentos HTTP para HTTPS.

[Redefinição de senha](../authentication/database.md)

## Autenticação e sessões

A autenticação verifica a identidade; o método de sessão o obtém e retém.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Os sistemas externos adicionam suas próprias configurações, por exemplo:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Não copie usuários ou senhas de amostra na produção. Mapeie explicitamente o acesso do administrador e teste um usuário normal e também um administrador. Consulte [Autenticação](../authentication/index.md).

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

A primeira solicitação após 24 horas atualiza o perfil. O intervalo 0 desativa essa verificação. Com o manipulador interno do PHP, o MRBS não criptografa as sessões.

### Sessões com cookies {#session-cookie}

`$auth['session'] = 'cookie'`

Se `$auth['session_cookie']['secret']` estiver ausente, vazio ou com o antigo valor padrão, o MRBS gera uma chave de assinatura aleatória e a armazena no banco de dados. Os usuários precisam entrar novamente.

A opção `$auth['session_cookie']['include_ip']` agora funciona. Com o valor padrão (`true`), uma mudança de endereço IP exige um novo login. Use `false` apenas se as mudanças frequentes prejudicarem o acesso.

## Controle de acesso

As configurações em `$auth` controlam a visibilidade pública e o comportamento de reserva privilegiada:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Revise as configurações relacionadas juntos. Um calendário público, um relatório público, um quiosque e uma reserva privada podem expor informações diferentes.

## Calendário e interface

As substituições globais comuns incluem:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

A formatação de data e hora reconhece a localidade. Copie a entrada `$datetime_formats` relevante completa ao substituir um formato, em vez de reconstruí-lo parcialmente.

## Regras de reserva

Muitas regras de reserva pertencem a uma área e são administradas no banco de dados. As configurações globais podem impor limites entre áreas ou restringir capacidades.

Mantenha as substituições de política em uma seção claramente identificada e documente o motivo comercial:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Teste reservas recorrentes, de vários dias e de administrador no limite da política.

## E-mail

Escolha um método de envio e configure remetente, destinatários, eventos e conexão:

```php
$mail_settings['admin_backend'] = 'smtp';
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['booker'] = true;

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Mantenha a verificação de certificado ativada. Consulte [Notificações por e-mail](email.md).

## Idioma e redação local

Defina um idioma padrão fixo somente quando a negociação do navegador for inadequada:

```php
$default_language_tokens = 'de';
```

Substitua rótulos individuais sem editar `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

O uso de `$vocab_override` preserva o texto local durante as atualizações. O fluxo de trabalho completo é abordado em [Texto e traduções](text-and-translations.md).

## Campos personalizados

Colunas personalizadas do banco de dados podem ser rotuladas e moldadas por meio da configuração:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$select_options['entry.catering'] = array(
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch'
);
$is_mandatory_field['entry.catering'] = true;
$is_private_field['entry.refreshments'] = true;
```

As alterações no banco de dados devem ser concluídas primeiro. Uma coluna personalizada `entry` requer uma coluna idêntica em `repeat`. Consulte [Campos personalizados](custom-fields.md) para tipos suportados, exemplos de esquema, validação, privacidade, ordem de campos e testes.

## Incluir segredos de outro arquivo

`config.inc.php` pode incluir outro arquivo, mas o caminho deve ser absoluto:

```php
require '/etc/mrbs/database-secrets.php';
```

O arquivo incluído deve retornar ou atribuir apenas os valores esperados e ser legível pelo processo PHP. Mantenha-o fora do diretório público do servidor Web.

Variáveis de ambiente também podem ser lidas explicitamente:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Valide se existe um valor obrigatório em vez de aceitar silenciosamente um segredo vazio.

## Multisite

Multisite usa configuração global mais uma configuração específica do site em `sites/<site>/`. No mínimo, todo site precisa de um prefixo de tabela isolado:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Autenticação, e-mail, tema e outras configurações podem variar de acordo com o site. Consulte [Multisite](../operations/multisite.md).

## Depuração

Ative o comportamento de depuração apenas temporariamente e nunca o exponha a usuários não confiáveis. A saída de depuração específica da integração pode conter dados de diretório, cabeçalhos, detalhes do servidor de correio ou informações pessoais.

Mantenha o registro de credenciais desativado:

```php
$auth['log_credentials'] = false;
```

## Manutenção segura para atualização

Para cada atualização MRBS:

1. Faça backup da configuração ativa.
2. Comece com `config.inc.php-sample` da nova versão.
3. Compare substituições antigas com novos padrões.
4. Transfira apenas configurações intencionais.
5. Remova variáveis obsoletas relatadas por verificações de compatibilidade.
6. Execute validação de sintaxe e testes funcionais.

Evite copiar os padrões antigos completos para a nova configuração; isso oculta novos padrões e dificulta atualizações posteriores.

## Lista de verificação de validação

```console
php -l /var/www/mrbs/config.inc.php
```

Então verifique:

- versões de aplicativos e bancos de dados em **Help**;
- conexão de banco de dados e prefixo de tabela;
- fuso horário da sala e comportamento de horário de verão;
- login, logout, expiração e mapeamento de administrador;
- opiniões públicas e privadas;
- criar, editar, excluir, recorrência e limites de política;
- remetente de e-mail, destinatários e TLS;
- relatórios, exportações, quiosque e multisite quando usados; e
- registros sem senhas ou dados privados.

## Layout de arquivo recomendado

Mantenha o arquivo curto e agrupado:

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Timezone
$timezone = 'Europe/Berlin';
$url_base = "https://example.org/mrbs";

// Database
$dbsys = 'mysql';
// ...

// Authentication
$auth['type'] = 'db';
$auth['session'] = 'php';

// Site-specific overrides
// ...
```

Cada substituição não óbvia deve explicar por que a instalação precisa dela.
