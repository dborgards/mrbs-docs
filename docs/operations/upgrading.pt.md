# Atualizando

Planeie uma atualização MRBS como uma alteração na aplicação e na base de dados.

## Antes da atualização

1. Leia as notas de lançamento de cada versão que está a ser cruzada.
2. Faça uma cópia de segurança da base de dados e verifique se pode ser restaurada.
3. Faça cópias de segurança de `config.inc.php`, temas personalizados, ficheiros de perguntas frequentes do site e outras alterações locais.
4. Registe o PHP atual, a base de dados, a autenticação e a configuração de correio.
5. Agende uma janela de manutenção para os sistemas de produção.

!!! warning

    Não substitua a instalação e presuma que as alterações locais sobreviverão. Compare a sua configuração com a nova amostra e volte a aplicar substituições intencionais.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS Notas de versão 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sessões com cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Se `$auth['session_cookie']['secret']` não estiver definido, estiver vazio ou mantiver o antigo valor predefinido, o MRBS gera uma chave de assinatura aleatória e guarda-a na base de dados. Os utilizadores têm de voltar a iniciar sessão.
- `$auth['session_cookie']['include_ip']` passa a ter efeito. Com o valor predefinido (`true`), uma mudança de endereço IP obriga a iniciar sessão novamente. Use `false` apenas se as mudanças frequentes dificultarem o acesso.

## 1.14.0 → 1.14.1 {#calendar-url}

**Importar um calendário por URL**

Use o URL HTTP ou HTTPS final. O nome do anfitrião deve resolver-se apenas em endereços IP públicos e o servidor web deve conseguir ligar-se diretamente ao anfitrião. O MRBS não segue redirecionamentos.

Se o calendário estiver numa intranet ou num endereço privado, descarregue-o e importe-o como ficheiro.

## 1.13.x → 1.14.0

- Remova do diretório web todas as cópias antigas de `checklang.php`. Execute [`check_language.php`](../admin-guide/text-and-translations.md) numa cópia de teste. Só os administradores indicados em `$auth['check_language_users']` têm acesso.
- O método [`config`](../authentication/index.md) deixou de incluir contas de exemplo. Defina os seus utilizadores em `$auth['user']` no ficheiro `config.inc.php`.
- Por predefinição, a autenticação [LDAP](../authentication/ldap.md) com palavra-passe exige LDAPS ou StartTLS. Se o StartTLS falhar, a ligação é sempre recusada.
- Por predefinição, o [POP3](../authentication/external.md#pop3) com USER/PASS exige uma ligação encriptada.
- Por predefinição, o [SMTP](../admin-guide/email.md) com autenticação exige TLS. Se `$smtp_settings['secure']` estiver vazio, é utilizado STARTTLS.

!!! warning

    Mantenha estas exceções desativadas. A sua ativação pode expor as palavras-passe na rede.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Com `db`, a reposição da palavra-passe exige o URL público completo em `$url_base`, incluindo protocolo, servidor e caminho. Caso contrário, a ligação fica oculta e os pedidos regressam ao início de sessão.

```php
$url_base = "https://example.org/mrbs";
```

- Com `ext` e `nw`, passe os argumentos com espaços num array. As cadeias são divididas nos espaços em branco, mesmo entre aspas.
- A exportação CSV antepõe um apóstrofo aos textos que começam por `=`, `+`, `-`, `@`, `TAB`, `CR`. Os números não mudam.
- Remova `$clipped`. A vista mensal continua a usar `$clipped_month`.

[Programa externo](../authentication/external.md) · [Pesquisa e relatórios](../user-guide/search-and-reports.md)

## Substitua os ficheiros da aplicação

Instale o conteúdo de `web/` num diretório novo. Se substituir os ficheiros no diretório antigo, podem ficar ficheiros obsoletos.

Em particular:

- comece pelo novo `config.inc.php-sample`;
- transferir os montantes necessários do antigo `config.inc.php`;
- reaplicar temas personalizados e conteúdo de perguntas frequentes deliberadamente; e
- não substitua os novos ficheiros padrão por cópias antigas.

## Atualização de base de dados

O esquema padrão mantém a versão 82. Não volte a executar os scripts de instalação.

MRBS atualiza os esquemas históricos suportados automaticamente quando a aplicação é executada pela primeira vez. Pode solicitar credenciais de base de dados com direitos para alterar tabelas.

Utilize uma conta de atualização dedicada se a conta da aplicação normal não puder alterar o esquema.

## Verificação

Confirme o servidor e o caminho da ligação de reposição recebida por correio. Reserve a mesma sala à mesma hora em duas sessões simultâneas. Só uma reserva deve ser aceite.

Após a atualização, teste:

- login e logout;
- acesso de administrador;
- visualizações de dia, semana e mês;
- criar, editar e eliminar;
- reservas recorrentes;
- aprovação e registo quando habilitado;
- investigação, relatórios e exportação;
- entrega de e-mail; e
- caminhos de fundo ou de integração, como LDAP, SAML ou login CMS.

Verifique a página do administrador **Help** para obter o MRBS esperado e as versões do esquema.

## Reverter

Uma reversão requer os ficheiros anteriores da aplicação e um backup de base de dados compatível. Restaurar apenas os ficheiros pode deixar a aplicação antiga ligada a um esquema mais recente.