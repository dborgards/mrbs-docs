# Autenticação LDAP

A autenticação LDAP verifica os utilizadores MRBS num diretório LDAP, como o OpenLDAP ou o Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

A extensão PHP LDAP deve ser instalada.

## Configurações de ligação

Configure os servidores de diretório, a versão do protocolo, a segurança de transporte, o nome distinto base e os filtros de pesquisa em `config.inc.php`. Copie as definições LDAP relevantes de `systemdefaults.inc.php` antes de as alterar.

Por predefinição, a autenticação LDAP com palavra-passe exige LDAPS ou StartTLS. Se o StartTLS falhar, a ligação é sempre recusada.

- LDAPS · `$ldap_host = 'ldaps://ldap.example.org';`
- StartTLS · `$ldap_host = 'ldap://ldap.example.org';` · `$ldap_tls = true;`

Instale e verifique a cadeia de certificados do servidor de diretório. Não desative a verificação para solucionar um problema de certificado.

## Pesquisa de utilizador

O nome de início de sessão é localizado utilizando o atributo e o filtro do utilizador configurados. Os layouts dos diretórios são diferentes, por isso teste com:

- um utilizador normal;
- um administrador;
- um utilizador fora da unidade organizacional permitida;
- uma conta desativada; e
- um nome de utilizador contendo caracteres não ASCII válidos, se aplicável.

[`ldap_escape()`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/lib/MRBS/Auth/AuthLdap.php)
· `LDAP_ESCAPE_FILTER` / `LDAP_ESCAPE_DN`

## Grupos e administradores

MRBS pode utilizar atributos de diretório e associação de grupo para identificar ou descrever utilizadores. Certifique-se de que o comportamento do grupo aninhado corresponde ao seu diretório e documente quais os grupos que concedem administração MRBS.

## Mapeamento de atributos

Os mapeamentos opcionais podem recuperar endereços de e-mail e nomes de apresentação:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Os nomes dos atributos e os formatos devolvidos variam entre as implementações LDAP.

## Solução de problemas com segurança

LDAP as opções de depuração podem expor os detalhes do diretório. Ative-os apenas para um teste limitado, restrinja o acesso à saída e desative-os imediatamente a seguir.

Quando o login falhar, verifique o transporte e os certificados antes de alterar os filtros ou as credenciais de pesquisa.