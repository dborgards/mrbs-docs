# Primeira configuração

Conclua estas etapas antes de abrir MRBS para usuários regulares.

## Crie o primeiro administrador

O método de autenticação padrão é `db`. Em uma nova instalação, MRBS solicita que você crie a primeira conta de administrador.

Use uma conta exclusiva com uma senha forte. Crie contas separadas de não administrador para reservas normais, em vez de usar a conta de administrador para o trabalho diário.

Se você selecionou outro back-end de autenticação, defina seu mapeamento de administrador antes de continuar. Consulte [Autenticação](../authentication/index.md).

## Crie uma área

Uma **area** agrupa quartos que compartilham um local, horário ou política de reserva. Os exemplos incluem um edifício, escritório, campus ou conjunto de equipamentos.

1. Faça login como administrador.
2. Abra **Quartos**.
3. Adicione uma área.
4. Defina seu fuso horário, horário de funcionamento, resolução de horário e política de reserva.
5. Salve a área.

As configurações de área armazenadas no banco de dados se aplicam a essa área. Alterações em `areadefaults.inc.php` ou substituições equivalentes afetam apenas áreas criadas posteriormente.

## Crie uma sala

Cada recurso reservável é representado como uma sala.

1. Abra a área de **Quartos**.
2. Adicione um quarto.
3. Dê a ele um nome e uma descrição claros.
4. Adicione detalhes de contato ou um endereço de administrador, se necessário.
5. Salve o quarto.

As salas podem representar mais do que salas de reunião físicas – por exemplo, veículos, equipamentos, mesas ou espaços de ensino.

## Faça uma reserva de teste

Abra uma visualização de calendário, escolha um horário disponível e crie uma breve reserva de teste. Verifique se:

- a reserva aparece no quarto e fuso horário esperados;
- outra reserva sobreposta for rejeitada;
- o criador pode editar ou excluir a reserva;
- um administrador pode gerenciá-lo; e
- destinatários de e-mail configurados recebem uma mensagem.

Exclua a reserva de teste quando a verificação for concluída.

## Revise a instalação

Como administrador, abra **Help** e confirme:

- MRBS relata versão 1.12.2;
- o sistema de banco de dados esperado está conectado;
- os métodos de autenticação e sessão pretendidos estão ativos;
- a hora do servidor e o fuso horário da sala estão corretos; e
- as extensões PHP necessárias são carregadas.

Então revise:

- [Segurança](../operations/security.md)
- [Usuários e permissões](../admin-guide/users-and-permissions.md)
- [Políticas de reserva](../admin-guide/booking-policies.md)
- [Notificações por e-mail](../admin-guide/email.md)