# MRBS Notas de versão 1.12.2

MRBS 1.12.2 foi lançado em 26 de maio de 2026. Este manual foi escrito para essa versão.

## Segurança

O lançamento inclui:

- prevenção de redirecionamentos abertos;
- correções para possíveis redirecionamentos abertos em vários caminhos;
- uma correção de redirecionamento aberto no modo quiosque, rastreada como CVE-2026-46688; e
- uma correção de falsificação de solicitação do lado do servidor relacionada à importação, rastreada como CVE-2026-46382.

## Compatibilidade e manutenção

Mudanças notáveis incluem:

- PHP Correções de compatibilidade 8.5;
- detecção aprimorada de drivers PDO ausentes;
- recomendações para as extensões `intl` e `mbstring`;
- Atualizações do PHPMailer;
- melhorias no manuseio de localidade e idioma; e
- dados de URL de fuso horário atualizados.

## Melhorias funcionais

A versão adiciona ou melhora:

- Componentes do iCalendar;
- importação e exportação de campos personalizados;
- valores padrão para campos personalizados de novas entradas;
- classificação de usuário sem distinção entre maiúsculas e minúsculas;
- tratamento de políticas de reserva para administradores; e
- Comportamento do quiosque em instalações multisite.

Para obter o histórico de alterações completo, leia o arquivo `NEWS` enviado com MRBS 1.12.2.

!!! note

    As notas de versão resumem as alterações; eles não substituem o [procedimento de atualização](../operations/upgrading.md) ou uma revisão da configuração local.