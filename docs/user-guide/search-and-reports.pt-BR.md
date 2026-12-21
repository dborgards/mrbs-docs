# Pesquisa e relatórios

A pesquisa ajuda os usuários a encontrar reservas. Os relatórios fornecem resultados estruturados para um intervalo de datas e podem ser exportados.

## Pesquisar

Use a pesquisa quando souber parte do título, descrição, criador ou outro campo indexado de uma reserva. Os resultados são paginados; o tamanho de página padrão é controlado por `$search["count"]`.

Os campos privados e os dados das reservas continuam sujeitos ao controle de acesso.

## Relatórios

Os relatórios podem ser filtrados por:

- intervalo de datas;
- área ou sala;
- tipo de reserva;
- criador;
- descrição ou outros campos de reserva; e
- campos personalizados adicionados ao banco de dados.

O período de relatório padrão é de 60 dias em MRBS 1.14.0.

## Exportar

Dependendo do relatório e da configuração da instalação, os resultados podem ser baixados como CSV, planilha ou outros formatos suportados.

As entradas do calendário também podem ser exportadas como dados do iCalendar. Destina-se à troca com clientes de calendário e outros sistemas de agendamento.

A exportação CSV adiciona um apóstrofo antes de textos que começam com `=`, `+`, `-`, `@`, `TAB`, `CR`. Os números não são alterados.

```text
@team  →  '@team
-12    →  -12
```

## Relatórios públicos

Os administradores podem expor relatórios selecionados sem autenticação normal usando chaves de relatório e listas de permissões. Isso está desabilitado por padrão.

!!! warning

    O acesso ao relatório público pode revelar informações de reserva. Restrinja áreas e salas permitidas, use chaves indecifráveis ​​e verifique o resultado enquanto estiver desconectado antes de publicar um link.
