# Segurança

A segurança depende do servidor Web, do PHP, da base de dados, da configuração do MRBS e do fornecedor de identidade selecionado.

## Mantenha o software atualizado

- **1.14.2** · O MRBS ignora a antiga chave de assinatura publicamente conhecida e associa por predefinição as sessões com cookies ao endereço IP do cliente.
- **1.14.1** · O MRBS bloqueia redirecionamentos para outros sites através de ligações de início de sessão manipuladas.
- **1.14.0** · Esta versão corrige falhas de XSS nas mensagens de importação de calendários e na vista de impressão do DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Remova do diretório web todas as cópias antigas de `checklang.php`.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS Notas de versão 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Mantenha PHP, a base de dados, o servidor web e o sistema operativo dentro dos ciclos de vida do fornecedor suportado.

## Proteja a configuração e o transporte

- Sirva MRBS em vez de HTTPS.
- Restrinja o acesso a `config.inc.php`.
- Mantenha a base de dados, SMTP, LDAP e as credenciais da API fora do controlo de origem.
- Verifique os pares e os nomes de host TLS.
- Alterne as credenciais após suspeita de exposição.

## Privilégios de base de dados

Utilize uma conta de base de dados de tempo de execução dedicada. Conceda apenas os privilégios exigidos pela aplicação. Utilize uma conta separada de alteração de esquema para atualizações quando for operacionalmente viável.

Os backups contêm dados de reservas e de utilizadores e requerem a mesma proteção que a base de dados de produção.

## Acesso público

Reveja explicitamente o comportamento de desligado:

- visibilidade dos detalhes da reserva;
- reservas privadas;
- pesquisas e relatórios públicos;
- modo quiosque;
- exportações de calendário; e
- nomes de registo.

Utilize `$auth['deny_public_access']` quando todo o acesso exigir uma sessão.

## Ficheiros de instalação

Não exponha utilitários de teste, scripts SQL, cópias de segurança, registos ou cópias de configuração através do servidor web. Ficheiros como `testdata.php` são para teste e não devem permanecer acessíveis ao público.

## Registo

Registe erros operacionais sem credenciais ou conteúdo de reserva privada. O registo de credenciais está desativado por defeito e deve permanecer desativado:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

Por predefinição, o MRBS oculta os nomes de utilizador, palavras-passe e chaves de reposição e de relatórios nos dados GET e POST do registo de erros.

## Revisão de rotina

Reveja regularmente:

- contas de administrador;
- contactos de administradores de área e de sala;
- chaves de relatórios públicos;
- segredos do fornecedor de identidade;
- restauro de backup;
- atualizações de dependências e lançamentos; e
- registos da web e de aplicações para acesso inesperado.
