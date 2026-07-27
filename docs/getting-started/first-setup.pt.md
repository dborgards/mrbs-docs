# Primeira configuração

Conclua estes passos antes de abrir MRBS para utilizadores regulares.

## Crie o primeiro administrador

O método de autenticação predefinido é `db`. Numa nova instalação, MRBS solicita que crie a primeira conta de administrador.

Utilize uma conta exclusiva com uma palavra-passe forte. Crie contas separadas de não administrador para reservas normais, em vez de utilizar a conta de administrador para o trabalho diário.

Se tiver selecionado outro back-end de autenticação, defina o seu mapeamento de administrador antes de continuar. Consulte [Autenticação](../authentication/index.md).

## Crie uma área

Uma **area** agrupa quartos que partilham um local, horário ou política de reserva. Os exemplos incluem um edifício, escritório, campus ou conjunto de equipamento.

1. Faça login como administrador.
2. Abrir **Quartos**.
3. Adicione uma área.
4. Defina o seu fuso horário, horário de funcionamento, resolução de horários e política de reservas.
5. Guarde a área.

As definições de área armazenadas na base de dados aplicam-se a essa área. As alterações em `areadefaults.inc.php` ou substituições equivalentes apenas afetam as áreas criadas posteriormente.

## Crie uma sala

Cada recurso reservável é representado como uma sala.

1. Abra a área de **Quartos**.
2. Adicione um quarto.
3. Dê-lhe um nome e uma descrição claros.
4. Adicione os dados de contacto ou um endereço de administrador, se necessário.
5. Guarde o quarto.

As salas podem representar mais do que salas de reunião físicas – por exemplo, veículos, equipamentos, mesas ou espaços de ensino.

## Faça uma reserva de teste

Abra uma vista de calendário, escolha um horário disponível e crie uma breve reserva de teste. Verifique se:

- a reserva aparece no quarto e fuso horário previstos;
- outra reserva sobreposta for rejeitada;
- o criador pode editar ou eliminar a reserva;
- um administrador pode geri-lo; e
- os destinatários de e-mail configurados recebem uma mensagem.

Apague a reserva de teste quando a verificação estiver concluída.

## Reveja a instalação

Como administrador, abra o **Help** e confirme:

- MRBS reporta a versão 1.12.2;
- o sistema de base de dados esperado está ligado;
- os métodos de autenticação e de sessão pretendidos estão ativos;
- a hora do servidor e o fuso horário da sala estão corretos; e
- são carregadas as extensões PHP necessárias.

Então reveja:

- [Segurança](../operations/security.md)
- [Utilizadores e permissões](../admin-guide/users-and-permissions.md)
- [Políticas de reserva](../admin-guide/booking-policies.md)
- [Notificações por e-mail](../admin-guide/email.md)