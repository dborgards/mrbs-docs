# Pesquisa e relatórios

A pesquisa ajuda os utilizadores a localizar reservas. Os relatórios apresentam resultados estruturados para um intervalo de datas e podem ser exportados.

## Pesquisar

Utilize a pesquisa quando souber parte do título, descrição, criador ou outro campo indexado de uma reserva. Os resultados são paginados; o tamanho de página predefinido é controlado por `$search["count"]`.

Os campos privados e os dados da reserva continuam sujeitos a controlo de acesso.

## Relatórios

Os relatórios podem ser filtrados por:

- intervalo de datas;
- área ou sala;
- tipo de reserva;
- criador;
- descrição ou outros campos de reserva; e
- campos personalizados adicionados à base de dados.

O período de reporte padrão é de 60 dias em MRBS 1.13.3.

## Exportar

Dependendo do relatório e da configuração da instalação, os resultados podem ser descarregados como CSV, folha de cálculo ou outros formatos suportados.

As entradas do calendário também podem ser exportadas como dados do iCalendar. Destina-se à troca com clientes de calendário e outros sistemas de agendamento.

A exportação CSV antepõe um apóstrofo aos textos que começam por `=`, `+`, `-`, `@`, `TAB`, `CR`. Os números não mudam.

```text
@team  →  '@team
-12    →  -12
```

## Relatórios públicos

Os administradores podem expor relatórios selecionados sem autenticação normal utilizando chaves de relatório e listas de permissões. Isto está desativado por padrão.

!!! warning

    O acesso ao relatório público pode revelar informações de reserva. Restrinja as áreas e salas permitidas, utilize chaves indecifráveis ​​e verifique o resultado enquanto estiver desligado antes de publicar um link.
