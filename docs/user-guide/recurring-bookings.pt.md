# Reservas recorrentes

As reservas recorrentes criam uma série a partir de um formulário de reserva. São úteis para reuniões semanais de equipa, revisões mensais, períodos de ensino e outros eventos regulares.

## Crie uma série

Quando a recorrência estiver disponível:

1. Crie uma reserva normalmente.
2. Active a opção de repetição.
3. Escolha o padrão e o intervalo de recorrência.
4. Defina a data de fim da série.
5. Reveja as datas geradas e guarde.

Os padrões exatos oferecidos dependem do modo de calendário configurado.

## Posições mensais

MRBS distingue entre um dia da semana numerado e o último dia da semana de um mês.

- **Quinta segunda-feira** cria uma ocorrência apenas em meses que contêm cinco segundas-feiras.
- **Última segunda-feira** utiliza a quarta segunda-feira quando um mês tem apenas quatro.

A mesma distinção se aplica à contagem decrescente a partir do final do mês.

## Conflitos e limites

Cada ocorrência gerada é verificada. Uma série pode falhar quando:

- uma ou mais datas entram em conflito com uma reserva existente;
- uma ocorrência viola uma política da área;
- a série ultrapassa o número máximo de entradas configurado; ou
- a data de fim solicitada está fora da janela de reserva permitida.

MRBS O padrão 1.12.2 é um máximo de 366 entradas geradas. Os administradores podem alterar `$max_rep_entrys`, mas devem manter um limite prático para evitar grandes séries acidentais.

## Alterar ou eliminar uma série

Ao editar ou eliminar uma reserva repetida, MRBS distingue entre uma única ocorrência e a série.

Utilize uma alteração de ocorrência única para uma exceção, como uma reunião movida. Altere a série quando a própria programação for alterada.

!!! warning

    Antes de eliminar ou alterar substancialmente uma série de longa duração, verifique se as ocorrências individuais já foram modificadas. Uma ação em toda a série pode afetar mais reservas do que o pretendido.