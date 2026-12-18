# Requisitos

MRBS 1.13.3 é um aplicativo PHP apoiado por MySQL, MariaDB ou PostgreSQL. Prepare o servidor de aplicativos e o banco de dados antes de instalar os arquivos.

## Plataforma suportada

| Componente | Mínimo | Recomendado |
| --- | --- | --- |
| PHP | 7.2.5 | Uma versão PHP atualmente suportada |
| MySQL | 5.5.3 | 5.7.5 ou posterior |
| Maria DB | Versão MySQL compatível | 10.0.2 ou posterior |
| PostgreSQL | 8.2 | Uma versão PostgreSQL atualmente suportada |
| Navegador | Navegador moderno | JavaScript ativado |

MRBS pode ser executado em qualquer servidor web suportado por PHP. Apache, nginx com PHP-FPM e IIS são escolhas comuns.

!!! note "Escopo da versão"

    Estes são os requisitos publicados em MRBS 1.13.3. Seu sistema operacional e fornecedor de banco de dados podem impor versões mais recentes com suporte.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/AUTHENTICATION.md)

## PHP extensões

Instale a extensão do banco de dados que você pretende usar, juntamente com as extensões necessárias e recomendadas abaixo.

| Extensão | Estado | Objetivo |
| --- | --- | --- |
| `iconv` | Obrigatório | Conversão e internacionalização de conjuntos de caracteres |
| `pdo_mysql` | Obrigatório para MySQL/MariaDB | Conexão de banco de dados |
| `pdo_pgsql` | Obrigatório para PostgreSQL | Conexão de banco de dados |
| `intl` | Recomendado | Formatação e agrupamento com reconhecimento de localidade |
| `mbstring` | Recomendado | Manipulação de string multibyte |

Outros recursos podem exigir extensões adicionais. A autenticação LDAP exige `ldap`; a autenticação IMAP exige `imap`; e algumas integrações têm requisitos próprios.

Verifique a instalação do PHP usada na linha de comando com:

```console
php --version
php --modules
```

O servidor web pode usar outra instalação do PHP. Após a configuração, um administrador pode abrir **Ajuda** no MRBS para consultar a versão do PHP e as extensões carregadas pelo aplicativo web.

## Acesso ao banco de dados

Criar:

- um banco de dados vazio para MRBS;
- uma conta de banco de dados que o aplicativo MRBS possa usar; e
- credenciais com direitos de alteração de esquema para instalação e atualizações.

A conta de atualização pode ser separada da conta do aplicativo com privilégios mais baixos. Sempre faça backup do banco de dados antes de uma atualização.

## Antes de continuar

Você deveria saber:

- o fuso horário dos salas reservados;
- se você usará MySQL/MariaDB ou PostgreSQL;
- o host do banco de dados, nome, nome de usuário e senha;
- a URL pública na qual MRBS será veiculado; e
- qual [método de autenticação](../authentication/index.md) você pretende usar.

Continue com [Instalação](installation.md).
