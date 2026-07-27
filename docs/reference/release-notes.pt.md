# MRBS Notas de versão 1.12.2

MRBS 1.12.2 foi lançado a 26 de maio de 2026. Este manual foi escrito para essa versão.

## Segurança

O lançamento inclui:

- prevenção de redireccionamentos abertos;
- correções para possíveis redireccionamentos abertos em vários caminhos;
- uma correção de redireccionamento aberto no modo quiosque, rastreada como CVE-2026-46688; e
- uma correção de falsificação de pedidos do lado do servidor relacionada com a importação, rastreada como CVE-2026-46382.

## Compatibilidade e manutenção

Mudanças notáveis incluem:

- correções de compatibilidade com PHP 8.5;
- deteção melhorada de drivers PDO em falta;
- recomendações para as extensões `intl` e `mbstring`;
- atualizações do PHPMailer;
- melhorias no manuseamento da localidade e do idioma; e
- dados de URL de fuso horário atualizados.

## Melhorias funcionais

A versão acrescenta ou melhora:

- Componentes do iCalendar;
- importação e exportação de campos personalizados;
- valores por defeito para campos personalizados de novas entradas;
- classificação do utilizador sem distinção entre maiúsculas e minúsculas;
- tratamento das políticas de reserva para administradores; e
- Comportamento do quiosque em instalações multi-site.

Para obter o histórico de alterações completo, leia o ficheiro `NEWS` enviado com MRBS 1.12.2.

!!! note

    As notas de versão resumem as alterações; não substituem o [procedimento de atualização](../operations/upgrading.md) ou uma revisão da configuração local.
