# Atualização

Planeje uma atualização MRBS como uma alteração no aplicativo e no banco de dados.

## Antes da atualização

1. Leia as notas de lançamento de cada versão que está sendo cruzada.
2. Faça backup do banco de dados e verifique se ele pode ser restaurado.
3. Faça backup de `config.inc.php`, temas personalizados, arquivos de perguntas frequentes do site e outras alterações locais.
4. Registre o PHP atual, banco de dados, autenticação e configuração de correio.
5. Agende uma janela de manutenção para sistemas de produção.

!!! warning

    Não substitua a instalação e presuma que as alterações locais sobreviverão. Compare sua configuração com a nova amostra e reaplique substituições intencionais.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Notas de versão do MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sessões com cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Se `$auth['session_cookie']['secret']` estiver ausente, vazio ou com o antigo valor padrão, o MRBS gera uma chave de assinatura aleatória e a armazena no banco de dados. Os usuários precisam entrar novamente.
- A opção `$auth['session_cookie']['include_ip']` agora funciona. Com o valor padrão (`true`), uma mudança de endereço IP exige um novo login. Use `false` apenas se as mudanças frequentes prejudicarem o acesso.

## 1.14.0 → 1.14.1 {#calendar-url}

**Importar um calendário por URL**

Use a URL HTTP ou HTTPS final. O nome do host deve resolver apenas para endereços IP públicos e o servidor web precisa conseguir acessar o host diretamente. O MRBS não segue redirecionamentos.

Se o calendário estiver na intranet ou em um endereço privado, baixe-o e importe-o como arquivo.

## 1.13.x → 1.14.0

- Remova todas as cópias antigas de `checklang.php` do diretório web. Execute [`check_language.php`](../admin-guide/text-and-translations.md) em uma cópia de teste. Somente os administradores listados em `$auth['check_language_users']` têm acesso.
- O método [`config`](../authentication/index.md) não inclui mais contas de exemplo. Cadastre seus usuários em `$auth['user']` no arquivo `config.inc.php`.
- Por padrão, a autenticação [LDAP](../authentication/ldap.md) com senha exige LDAPS ou StartTLS. Se o StartTLS falhar, a conexão será sempre recusada.
- Por padrão, o [POP3](../authentication/external.md#pop3) com USER/PASS exige uma conexão criptografada.
- Por padrão, o [SMTP](../admin-guide/email.md) autenticado exige TLS. Se `$smtp_settings['secure']` estiver vazio, será usado STARTTLS.

!!! warning

    Mantenha essas exceções desativadas. Ativá-las pode expor senhas na rede.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Com `db`, para redefinir a senha, informe em `$url_base` a URL pública completa com protocolo, host e caminho. Caso contrário, o link fica oculto e as solicitações voltam à página de login.

```php
$url_base = "https://example.org/mrbs";
```

- Para `ext` e `nw`, passe os argumentos com espaços em um array. As strings são divididas nos espaços em branco mesmo entre aspas.
- A exportação CSV adiciona um apóstrofo antes de textos que começam com `=`, `+`, `-`, `@`, `TAB`, `CR`. Os números não são alterados.
- Remova `$clipped`. A visualização mensal ainda usa `$clipped_month`.

[Programa externo](../authentication/external.md) · [Pesquisa e relatórios](../user-guide/search-and-reports.md)

## Substitua os arquivos do aplicativo

Instale o conteúdo de `web/` em um novo diretório. A substituição dos arquivos no diretório antigo pode deixar arquivos obsoletos.

Em particular:

- comece com o novo `config.inc.php-sample`;
- transferir os valores necessários do antigo `config.inc.php`;
- reaplicar temas personalizados e conteúdo de perguntas frequentes deliberadamente; e
- não substitua novos arquivos padrão por cópias antigas.

## Atualização de banco de dados

O esquema padrão continua na versão 82. Não execute os scripts de instalação novamente.

MRBS atualiza esquemas históricos suportados automaticamente quando o aplicativo é executado pela primeira vez. Pode solicitar credenciais de banco de dados com direitos para alterar tabelas.

Use uma conta de atualização dedicada se a conta do aplicativo normal não puder alterar o esquema.

## Verificação

Confira o host e o caminho do link no e-mail de redefinição. Reserve a mesma sala no mesmo horário em duas sessões simultâneas. Só uma reserva deve ser aceita.

Após a atualização, teste:

- login e logout;
- acesso de administrador;
- visualizações de dia, semana e mês;
- criar, editar e excluir;
- reservas recorrentes;
- aprovação e registro quando habilitado;
- pesquisa, relatórios e exportação;
- entrega de e-mail; e
- fluxos de autenticação ou integração, como LDAP, SAML ou login por CMS.

Verifique a página do administrador **Help** para obter o MRBS esperado e as versões do esquema.

## Reverter

Uma reversão requer os arquivos anteriores do aplicativo e um backup de banco de dados compatível. Restaurar apenas os arquivos pode deixar o aplicativo antigo conectado a um esquema mais recente.
