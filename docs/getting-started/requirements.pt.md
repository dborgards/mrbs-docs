# Requisitos

MRBS 1.14.2 é uma aplicação PHP apoiada por MySQL, MariaDB ou PostgreSQL. Prepare o servidor de aplicações e a base de dados antes de instalar os ficheiros.

## Plataforma suportada

| Componente | Mínimo | Recomendado |
| --- | --- | --- |
| PHP | 7.2.5 | Uma versão PHP atualmente suportada |
| MySQL | 5.5.3 | 5.7.5 ou posterior |
| Maria DB | Versão MySQL compatível | 10.0.2 ou posterior |
| PostgreSQL | 8.2 | Uma versão PostgreSQL atualmente suportada |
| Navegador | Navegador moderno | JavaScript ativado |

MRBS pode ser executado em qualquer servidor web suportado por PHP. Apache, nginx com PHP-FPM e IIS são escolhas comuns.

!!! note "Âmbito da versão"

    Estes são os requisitos publicados em MRBS 1.14.2. O seu sistema operativo e fornecedor de base de dados podem impor versões mais recentes suportadas.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## PHP extensões

Instale a extensão da base de dados que pretende utilizar, juntamente com as extensões necessárias e recomendadas abaixo.

| Extensão | Estado | Objetivo |
| --- | --- | --- |
| `iconv` | Obrigatório | Conversão e internacionalização de conjuntos de caracteres |
| `pdo_mysql` | Obrigatório para MySQL/MariaDB | Ligação de banco de dados |
| `pdo_pgsql` | Obrigatório para PostgreSQL | Ligação de banco de dados |
| `intl` | Recomendado | Formatação e agrupamento com reconhecimento de localidade |
| `mbstring` | Recomendado | Manipulação de strings multibyte |

Outros recursos podem exigir extensões adicionais. LDAP necessidades de autenticação `ldap`; Necessidades de autenticação IMAP `imap`; e algumas integrações têm os seus próprios requisitos.

Verifique a instalação da linha de comandos ativa PHP com:

```console
php --version
php --modules
```

O servidor web pode utilizar uma instalação PHP diferente. Após a configuração, um administrador pode abrir **Help** em MRBS para ver a versão PHP e as extensões carregadas utilizadas pela aplicação web.

## Acesso à base de dados

Criar:

- uma base de dados vazia para MRBS;
- uma conta de base de dados MRBS pode ser utilizada em tempo de execução; e
- credenciais com direitos de alteração de esquema para instalação e atualizações.

A conta de atualização pode ser separada da conta da aplicação com privilégios mais baixos. Faça sempre o backup da base de dados antes de uma atualização.

## Antes de continuar

Deveria saber:

- o fuso horário dos salas reservados;
- se irá utilizar MySQL/MariaDB ou PostgreSQL;
- o host da base de dados, nome, nome de utilizador e palavra-passe;
- o URL público no qual o MRBS será veiculado; e
- qual [método de autenticação](../authentication/index.md) pretende utilizar.

Continue com [Instalação](installation.md).
