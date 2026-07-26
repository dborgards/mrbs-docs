---
hide:
  - navigation
  - toc
---

# Salas de reunião, sem rastro de papel

MRBS é um aplicativo gratuito baseado na web para reserva de salas de reunião e outros recursos compartilhados. Este manual cobre **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Instalar MRBS**

    ---

    Prepare PHP e um banco de dados, instale o aplicativo e conclua a configuração inicial.

    [:octicons-arrow-right-24: Comece](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Use o calendário**

    ---

    Encontre uma sala, crie reservas e gerencie reuniões recorrentes.

    [:octicons-arrow-right-24: Guia do usuário](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Execute sua instalação**

    ---

    Configure áreas, salas, usuários, autenticação, email e política de reserva.

    [:octicons-arrow-right-24: Guia do administrador](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Operar com segurança**

    ---

    Planeje atualizações, proteja a implantação, solucione problemas e mantenha o banco de dados.

    [:octicons-arrow-right-24: Guia de operações](operations/security.md)

</div>

## Escolha o seu caminho

=== "Nova instalação"

    1. Verifique o [requisitos](getting-started/requirements.md).
    2. Siga o [guia de instalação](getting-started/installation.md).
    3. Preencha o [primeira configuração](getting-started/first-setup.md).

=== "Instalação existente"

    1. Leia o [guia de atualização](operations/upgrading.md).
    2. Faça backup do banco de dados e da configuração.
    3. Revise o [Notas de versão 1.12.2](reference/release-notes.md).

=== "Preciso configurar algo"

    Comece com [visão geral da configuração](admin-guide/configuration.md) e use [referência de configuração](reference/configuration.md) para localizar a configuração relevante.

!!! info "Documentação específica da versão"

    Este manual descreve MRBS 1.12.2. As configurações e o comportamento no branch de desenvolvimento ou em versões mais antigas podem ser diferentes.

## O que MRBS fornece

- Visualizações de calendário de dia, semana, mês e ano
- Reservas recorrentes flexíveis
- Prevenção de conflitos e políticas de reserva configuráveis
- Suporte MySQL e PostgreSQL
- Vários back-ends de autenticação e níveis de acesso
- Notificações por e-mail, relatórios e exportação de calendário
- Vários idiomas e configuração por área

MRBS é distribuído sob a Licença Pública Geral GNU. Código-fonte, downloads e rastreamento de problemas estão disponíveis em [Projeto MRBS no GitHub](https://github.com/meeting-room-booking-system/mrbs-code).