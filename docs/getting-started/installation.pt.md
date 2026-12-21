# Instalação

Uma instalação MRBS tem três partes: ficheiros de aplicação, tabelas de base de dados e configuração do site.

## 1. Instale os ficheiros da aplicação

Descarregue a versão MRBS 1.14.0 e descomprima-a fora da raiz da web. Publique o conteúdo do seu diretório `web/` no URL onde MRBS deve estar disponível.

Por exemplo:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.0.tar.gz -o mrbs-1.14.0.tar.gz
tar -xzf mrbs-1.14.0.tar.gz
cd mrbs-code-1.14.0
cp -R web /var/www/mrbs
```

Configure o servidor web de modo a que `/var/www/mrbs` seja a raiz do documento da aplicação ou seja exposto como um caminho dedicado.

!!! warning "Publicar apenas o diretório da aplicação"

    A versão contém scripts de base de dados e ficheiros de projeto fora de `web/`. Não precisam de ser acessíveis ao público.

## 2.º Crie o banco de dados

=== "MySQL ou MariaDB"

    Crie a base de dados e carregue o esquema fornecido com a versão:

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    Crie uma base de dados UTF-8 e carregue o esquema PostgreSQL:

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    Reveja `grant.pg.sql` se a conta da base de dados da aplicação necessitar de permissões explícitas.

Os scripts de esquema utilizam o prefixo de tabela `mrbs_`. Se alterar `$db_tbl_prefix`, aplique o mesmo prefixo de forma consistente ao esquema.

## 3.º Crie a configuração

Copie o ficheiro de exemplo:

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Edite `config.inc.php` e defina, pelo menos, o fuso horário e a ligação à base de dados:

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Guarde `$db_login` e `$db_password` num ficheiro fora da raiz web. Inclua-o em `config.inc.php` através de um caminho absoluto.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

Para PostgreSQL, utilize:

```php
$dbsys = "pgsql";
```

Apenas a conta do servidor web e os administradores de confiança devem poder ler ambos os ficheiros.

Com `db`, a reposição da palavra-passe exige o URL público completo em `$url_base`, incluindo protocolo, servidor e caminho. Caso contrário, a ligação fica oculta e os pedidos regressam ao início de sessão.

## 4.º Abra MRBS

Visite o URL configurado, por exemplo:

```text
https://rooms.example.org/
```

Com o método de autenticação padrão `db`, o MRBS solicita que crie o primeiro administrador. Continue com [Primeira configuração](first-setup.md).

## Propriedade de configuração

Não edite `systemdefaults.inc.php` ou `areadefaults.inc.php`. Copie apenas as definições que precisa de substituir em `config.inc.php`.

Esta separação é importante durante as atualizações:

- `systemdefaults.inc.php` contém os padrões da aplicação;
- `areadefaults.inc.php` contém normas para áreas recém-criadas;
- `config.inc.php` contém as suas substituições específicas da instalação.