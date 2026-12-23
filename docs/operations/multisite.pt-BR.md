# Multisite

O modo multisite permite que uma única instalação do código do MRBS atenda a vários sites separados logicamente.

```php
$multisite = true;
```

Cada site possui um diretório de configuração:

```text
sites/
└── example/
    └── config.inc.php
```

Os sites são selecionados usando a string de consulta:

```text
https://rooms.example.org/?site=example
```

Informe um único nome de diretório em `site`. O MRBS retorna HTTP 403 para `.`, `..` ou nomes que contenham `/`, `\` ou um byte nulo.

## Modelo de isolamento

Cada site deve usar no mínimo seu próprio prefixo de tabela:

```php
$db_tbl_prefix = 'example_';
```

A configuração do site também pode substituir o tema, a autenticação, o email e outras configurações.

!!! warning

    Multisite é um código de aplicativo compartilhado, não um forte isolamento de locatário. Um erro de configuração ou vulnerabilidade de aplicativo pode afetar mais de um site. Use implantações separadas onde for necessário um isolamento mais forte.

## Considerações operacionais

- Faça backup das tabelas e configurações de cada site.
- Aplique atualizações a todos os sites juntos porque eles compartilham código.
- Teste a autenticação separadamente para cada site.
- Certifique-se de que os links gerados mantenham a seleção do site.
- Verifique o modo quiosque e os relatórios públicos em cada contexto do site.
- Documente os prefixos da tabela para evitar manutenção acidental entre sites.

A autenticação multisite do WordPress não é suportada pela integração MRBS 1.14.2.

[Redefinição de senha](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
