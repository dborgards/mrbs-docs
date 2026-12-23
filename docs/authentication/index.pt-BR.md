# Escolha um método de autenticação

A autenticação responde a duas perguntas distintas:

1. **Método de sessão:** como MRBS obtém e lembra a identidade do usuário.
2. **Método de autenticação:** como MRBS verifica credenciais.

Os padrões são sessões PHP e autenticação de banco de dados:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Sessões com cookies](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Níveis de acesso

O MRBS distingue usuários anônimos, usuários autenticados e administradores. A autenticação estabelece a identidade; a configuração e o método de autenticação selecionado determinam o nível de acesso.

## Métodos disponíveis em 1.14.2

| Método | Usar quando |
| --- | --- |
| `db` | MRBS deve gerenciar seus próprios usuários e senhas |
| `db_ext` | Os usuários são armazenados em outro banco de dados SQL |
| `ldap` | A organização possui LDAP ou Active Directory |
| `imap`, `imap_php`, `pop3` | Um servidor de e-mail verifica credenciais |
| `cas` | A organização usa um serviço de logon único CAS |
| `saml` | Um provedor de identidade SAML está disponível através do SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS deve usar uma identidade de site existente |
| `config` | Uma pequena lista de usuários configurada localmente é suficiente |
| `ext` | Um programa externo confiável realiza verificação |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Nenhuma verificação de credencial é necessária |

O método `config` não inclui mais contas de exemplo. Cadastre seus usuários em `$auth['user']` no arquivo `config.inc.php`.

Por padrão, o [POP3](external.md#pop3) com USER/PASS exige uma conexão criptografada.

!!! warning

    Não selecione um método de autenticação apenas porque é fácil de ativar. Considere a propriedade da senha, o ciclo de vida da conta, a segurança do transporte, o mapeamento do administrador e os procedimentos de recuperação.

## Guia de decisão

- Para uma instalação independente, comece com [autenticação de banco de dados](database.md).
- Para um diretório de organização gerenciado, use [LDAP](ldap.md).
- Para login único estabelecido, consulte [provedores de identidade externos](external.md).
- Evite `config` para instalações grandes ou voltadas para a Internet.
- Use `none` somente quando as ações de reserva forem intencionalmente irrestritas e outros controles fornecerem um limite adequado.

## Teste antes do lançamento

Verifique login, logout, expiração de sessão, contas desabilitadas, mapeamento de administrador e comportamento bem-sucedidos e malsucedidos quando o provedor de identidade estiver indisponível.

Mantenha um caminho de recuperação documentado para que um erro de configuração do provedor de identidade não bloqueie permanentemente todos os administradores.
