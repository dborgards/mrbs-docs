---
hide:
  - navigation
  - toc
---

# Reserva de salas de reunião sem formulários em papel

MRBS é uma aplicação gratuita baseada na web para reserva de salas de reunião e outros recursos partilhados. Este manual abrange **MRBS 1.12.2**.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Instalar MRBS**

    ---

    Prepare PHP e uma base de dados, instale a aplicação e conclua a configuração inicial.

    [:octicons-arrow-right-24: Comece](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **Utilizar o calendário**

    ---

    Encontre uma sala, crie reservas e gerencie reuniões recorrentes.

    [:octicons-arrow-right-24: Manual do utilizador](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **Execute a sua instalação**

    ---

    Configure áreas, salas, utilizadores, autenticação, email e política de reservas.

    [:octicons-arrow-right-24: Guia do administrador](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **Operar em segurança**

    ---

    Planeie atualizações, proteja a implementação, solucione problemas e mantenha a base de dados.

    [:octicons-arrow-right-24: Guia de operações](operations/security.md)

</div>

## Escolha o seu caminho

=== "Nova instalação"

    1. Verifique os [requisitos](getting-started/requirements.md).
    2. Siga o [guia de instalação](getting-started/installation.md).
    3. Conclua a [primeira configuração](getting-started/first-setup.md).

=== "Instalação existente"

    1. Leia o [guia de atualização](operations/upgrading.md).
    2. Faça cópias de segurança da base de dados e da configuração.
    3. Reveja as [notas de versão 1.12.2](reference/release-notes.md).

=== "Preciso de configurar algo"

    Comece por [visão geral da configuração](admin-guide/configuration.md) e utilize [referência de configuração](reference/configuration.md) para localizar a configuração relevante.

!!! info "Documentação específica da versão"

    Este manual descreve MRBS 1.12.2. As definições e o comportamento no branch de desenvolvimento ou em versões mais antigas podem ser diferentes.

## O que o MRBS fornece

- Visualizações de calendário de dia, semana, mês e ano
- Reservas recorrentes flexíveis
- Prevenção de conflitos e políticas de reservas configuráveis
- Suporte MySQL e PostgreSQL
- Vários back-ends de autenticação e níveis de acesso
- Notificações por e-mail, relatórios e exportação de calendários
- Vários idiomas e configuração por área

MRBS é distribuído sob a Licença Pública Geral GNU. O código-fonte, downloads e rastreio de problemas estão disponíveis em [Projeto MRBS no GitHub](https://github.com/meeting-room-booking-system/mrbs-code).
