# Segurança

A segurança depende do servidor web, PHP, banco de dados, configuração MRBS e do provedor de identidade selecionado.

## Mantenha o software atualizado

- **1.14.2** · O MRBS ignora a antiga chave de assinatura conhecida publicamente e, por padrão, vincula as sessões com cookies ao endereço IP do cliente.
- **1.14.1** · O MRBS bloqueia redirecionamentos para outros sites por meio de links de login manipulados.
- **1.14.0** · Esta versão corrige vulnerabilidades de XSS nas mensagens de importação de calendários e na visualização de impressão do DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Remova todas as cópias antigas de `checklang.php` do diretório web.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [Notas de versão do MRBS 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Mantenha PHP, o banco de dados, o servidor web e o sistema operacional dentro dos ciclos de vida do fornecedor suportado.

## Proteja a configuração e as comunicações

- Disponibilize o MRBS somente por HTTPS.
- Restrinja o acesso a `config.inc.php`.
- Mantenha o banco de dados, SMTP, LDAP e credenciais de API fora do controle de origem.
- Verifique os certificados e nomes de host TLS.
- Troque as credenciais após qualquer suspeita de exposição.

## Privilégios de banco de dados

Use uma conta de banco de dados do aplicativo dedicada. Conceda apenas os privilégios exigidos pelo aplicativo. Use uma conta separada de alteração de esquema para atualizações quando for operacionalmente viável.

Os backups contêm dados de reservas e de usuários e exigem a mesma proteção que o banco de dados de produção.

## Acesso público

Revise explicitamente o comportamento de desconectado:

- visibilidade dos detalhes da reserva;
- reservas privadas;
- pesquisas e relatórios públicos;
- modo quiosque;
- exportações de calendário; e
- nomes de registro.

Use `$auth['deny_public_access']` quando todo acesso exigir uma sessão.

## Arquivos de instalação

Não exponha utilitários de teste, scripts SQL, backups, logs ou cópias de configuração por meio do servidor web. Arquivos como `testdata.php` são para teste e não devem permanecer acessíveis ao público.

## Registro

Registre erros operacionais sem credenciais ou conteúdo de reserva privada. O registro de credenciais está desabilitado por padrão e deve permanecer desabilitado:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

Por padrão, o MRBS oculta nomes de usuário, senhas e chaves de redefinição e de relatórios nos dados GET e POST do log de erros.

## Revisão de rotina

Revise regularmente:

- contas de administrador;
- contatos de administradores de área e sala;
- chaves de relatórios públicos;
- segredos do provedor de identidade;
- restauração de backup;
- atualizações de dependências e lançamentos; e
- logs da web e de aplicativos para acesso inesperado.
