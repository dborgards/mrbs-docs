# Reservas periódicas

Una reserva periódica crea una serie desde un único formulario. Es útil para
reuniones semanales, revisiones mensuales, periodos lectivos y otros eventos
regulares.

## Crear una serie

Cuando la repetición está disponible:

1. Cree una reserva normalmente.
2. Active la opción de repetición.
3. Elija el patrón y el intervalo.
4. Establezca la fecha final.
5. Revise las fechas generadas y guarde.

Los patrones disponibles dependen del modo de calendario configurado.

## Posiciones mensuales

MRBS distingue entre un día numerado y el último día correspondiente del mes.

- **Quinto lunes** solo crea una aparición en meses con cinco lunes.
- **Último lunes** utiliza el cuarto cuando el mes solo tiene cuatro.

La misma distinción se aplica al contar desde el final del mes.

## Conflictos y límites

Se comprueba cada aparición. La serie puede fallar si:

- una fecha entra en conflicto con otra reserva;
- una aparición infringe la política del área;
- se supera el número máximo de entradas; o
- la fecha final queda fuera de la ventana permitida.

MRBS 1.12.2 limita por defecto la generación a 366 entradas. Los
administradores pueden cambiar `$max_rep_entrys`, pero deben mantener un límite
práctico para evitar series enormes por accidente.

## Cambiar o eliminar una serie

Al editar o borrar, MRBS distingue entre una única aparición y toda la serie.

Cambie una aparición para una excepción, como una reunión aplazada. Cambie la
serie cuando se modifique el horario completo.

!!! warning

    Antes de eliminar o cambiar sustancialmente una serie larga, compruebe si
    algunas apariciones ya se modificaron. Una acción global puede afectar a
    más reservas de las previstas.
