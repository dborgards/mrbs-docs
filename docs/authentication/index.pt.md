# Escolha um método de autenticação

A autenticação responde a duas questões distintas:

1. **Método de sessão:** como MRBS obtém e recorda a identidade do utilizador.
2. **Método de autenticação:** como MRBS verifica as credenciais.

Os padrões são sessões PHP e autenticação de base de dados:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Sessões com cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Níveis de acesso

O MRBS distingue utilizadores anónimos, utilizadores autenticados e administradores. A autenticação estabelece a identidade; a configuração e o método de autenticação selecionado determinam o nível de acesso.

## Métodos disponíveis em 1.14.2

| Método | Usar quando |
| --- | --- |
| `db` | MRBS deve gerir os seus próprios utilizadores e palavras-passe |
| `db_ext` | Os utilizadores são armazenados noutra base de dados SQL |
| `ldap` | A organização possui LDAP ou Active Directory |
| `imap`, `imap_php`, `pop3` | Um servidor de e-mail verifica as credenciais |
| `cas` | A organização utiliza um serviço de logon único CAS |
| `saml` | Um fornecedor de identidade SAML está disponível através do SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS deve utilizar uma identidade de site existente |
| `config` | Uma pequena lista de utilizadores configurada localmente é suficiente |
| `ext` | Um programa externo fiável realiza a verificação |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Nenhuma verificação de credencial é necessária |

O método `config` deixou de incluir contas de exemplo. Defina os seus utilizadores em `$auth['user']` no ficheiro `config.inc.php`.

Por predefinição, o [POP3](external.md#pop3) com USER/PASS exige uma ligação encriptada.

!!! warning

    Não selecione um método de autenticação apenas porque é fácil de ativar. Considere a propriedade da palavra-passe, o ciclo de vida da conta, a segurança do transporte, o mapeamento do administrador e os procedimentos de recuperação.

## Guia de decisão

- Para uma instalação independente, comece por [autenticação de base de dados](database.md).
- Para um diretório de organização gerido, utilize [LDAP](ldap.md).
- Para um login único estabelecido, consulte [Fornecedores de identidade externos](external.md).
- Evite `config` para instalações grandes ou viradas para a Internet.
- Utilize `none` apenas quando as ações de reserva forem intencionalmente irrestritas e outros controlos fornecerem um limite adequado.

## Teste antes do lançamento

Verifique o login, logout, expiração de sessão, contas desativadas, mapeamento de administrador e comportamento bem-sucedidos e malsucedidos quando o fornecedor de identidade estiver indisponível.

Mantenha um caminho de recuperação documentado para que um erro de configuração do fornecedor de identidade não bloqueie permanentemente todos os administradores.
