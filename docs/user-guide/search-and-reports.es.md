# Búsqueda e informes

La búsqueda ayuda a encontrar reservas. Los informes ofrecen resultados
estructurados para un intervalo y se pueden exportar.

## Búsqueda

Úsela si conoce parte del título, descripción, creador u otro campo indexado.
Los resultados se paginan; `$search["count"]` controla el tamaño de página
predeterminado.

Los campos privados y detalles siguen sujetos al control de acceso.

## Informes

Se pueden filtrar por:

- intervalo de fechas;
- área o sala;
- tipo de reserva;
- creador;
- descripción u otros campos; y
- campos personalizados añadidos a la base.

En MRBS 1.14.2 el periodo predeterminado es de 60 días.

## Exportación

Según el informe y la configuración, los resultados pueden descargarse como
CSV, hoja de cálculo u otros formatos compatibles.

Las entradas también pueden exportarse como datos iCalendar para intercambiar
con calendarios y otros sistemas de planificación.

Al exportar a CSV se antepone un apóstrofo a los textos que empiezan por `=`, `+`,
`-`, `@`, `TAB`, `CR`. Los números no cambian. Comprobar las importaciones
posteriores.

```text
@team  →  '@team
-12    →  -12
```

## Informes públicos

Los administradores pueden exponer determinados informes sin autenticación
normal mediante claves y listas de permitidos. Está desactivado por defecto.

!!! warning

    El acceso público puede revelar datos de reservas. Limite las áreas y salas,
    use claves imposibles de adivinar y compruebe el resultado sin iniciar
    sesión antes de publicar el enlace.
