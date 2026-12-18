# Políticas de reserva

La política se configura principalmente por área. Debe expresar reglas de
operación, sin depender de que los usuarios las recuerden.

## Límites temporales

Un área puede definir:

- antelación mínima y máxima para crear;
- antelación mínima y máxima para eliminar;
- duración máxima;
- primera y última fecha permitida;
- días laborables y festivos admitidos; y
- cuándo se abre la reserva en modo por periodos.

## Límites de uso

MRBS puede limitar el número o tiempo total reservado por un usuario al día,
semana, mes, año o para todas las reservas futuras.

Hay límites globales y por área. Documente la política resultante,
especialmente cuando coincidan varios.

## Reservas simultáneas

De forma predeterminada, una sala no admite solapamientos. Otras reglas pueden
impedir que un usuario mantenga reservas simultáneas entre salas o áreas.

## Aprobación

Cuando está activada, los administradores responsables revisan las reservas.
Configure destinatarios y compruebe que las solicitudes pendientes sean
visibles para las personas adecuadas.

## Comportamiento de administradores

Tradicionalmente los administradores omiten algunas políticas. MRBS 1.13.3
puede obligarlos también a cumplirlas.

Úselo cuando la política represente una restricción operativa o de seguridad,
no una simple comodidad.

## Exenciones

Determinados tipos pueden quedar exentos de límites concretos. Mantenga las
exenciones reducidas y documente su motivo.

El formulario vuelve a comprobar la duración máxima al cambiar el tipo de reserva.
Definir por separado las excepciones para horas y períodos.

```php
$exempt_types['max_duration_secs'] = ['A'];
$exempt_types['max_duration_periods'] = ['B'];
```

## Probar casos límite

Para cada regla importante, pruebe:

- exactamente en el límite;
- justo fuera;
- una serie periódica;
- una reserva de varios días;
- un usuario normal;
- un administrador; y
- una reserva trasladada entre áreas.
