# Fornecedores de identidade externos

O MRBS 1.14.0 pode ser integrado com vários sistemas de identidade existentes. Dê preferência ao método que a organização já utiliza e suporta.

## CAS

Configure o host, a porta e o contexto CAS e forneça um caminho de certificado CA fidedigno.

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Mantenha a validação do servidor ativada na produção.

## SAML

O suporte SAML utiliza uma instalação existente do SimpleSAMLphp. Configure o seu caminho absoluto, a fonte de autenticação e o mapeamento de atributos:

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Mapear uma identidade única e imutável para o nome de utilizador MRBS. Teste a ausência e alterações de atributos, bem como o percurso de sucesso.

## WordPress e Joomla

Estes métodos carregam o CMS circundante e reutilizam as suas contas e funções. Configure o caminho de instalação relativo e mapeie explicitamente as funções de utilizador e administrador.

As atualizações do CMS podem afetar o comportamento de integração. Teste o login MRBS após cada atualização do CMS.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

A integração Wix utiliza uma chave API do site e um selo ou informações de perfil. Mantenha as credenciais da API fora do repositório e utilize as permissões mais restritas disponíveis.

## Banco de dados externo

`db_ext` lê os utilizadores de uma base de dados SQL separada. Configure uma conta de base de dados dedicada de leitura apenas sempre que possível e selecione o formato de palavra-passe correto.

## Programa externo

O método `ext` passa o trabalho de autenticação para um executável configurado. Trate o programa e cada argumento como sensíveis à segurança. Evite a interpolação de shell, restrinja as permissões do sistema de ficheiros e nunca registe palavras-passe.

Com `ext` e `nw`, passe os argumentos com espaços num array. As cadeias são divididas nos espaços em branco, mesmo entre aspas.

**`ext`**

```php
$auth['type'] = 'ext';
$auth['prog'] = '/usr/local/bin/check-user';
$auth['params'] = ['/etc/room service/users', '#USERNAME#', '#PASSWORD#'];
```

**`nw`** · `-S … -U username` · STDIN (`password`)

```php
$auth['type'] = 'nw';
$auth['prog'] = '/usr/local/bin/check-netware';
$auth['params'] = ['Server A'];
```

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md)

## POP3

Por predefinição, o POP3 com USER/PASS exige uma ligação encriptada.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Lista de verificação de implementação

- Verifique o fornecedor de identidade TLS.
- Mapeie os administradores explicitamente.
- Teste o logout e a expiração da sessão.
- Teste os utilizadores desativados e removidos.
- Defina o comportamento durante o tempo de inatividade do fornecedor.
- Mantenha um procedimento de recuperação para erros de configuração.
