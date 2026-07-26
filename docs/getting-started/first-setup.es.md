# Configuración inicial

## Crear el primer administrador

Con la autenticación `db` predeterminada, una instalación vacía solicita la
creación del primer administrador. Conviene usar después una cuenta normal
distinta para las reservas diarias.
Con otro backend, configure primero los administradores. Véase
[Autenticación](../authentication/index.md).

## Crear un área

Un **área** agrupa salas con zona horaria, horario o políticas comunes.

1. Iniciar sesión como administrador.
2. Abrir **Salas**.
3. Añadir un área.
4. Configurar zona horaria, horario, resolución y políticas.
5. Guardar.

Los valores de áreas existentes se almacenan en la base. Cambiar los valores
predeterminados solo afecta a áreas creadas posteriormente.

## Crear una sala

1. Abrir el área en **Salas**.
2. Añadir una sala.
3. Darle nombre y descripción claros.
4. Añadir los contactos necesarios.
5. Guardar.

Una sala también puede ser vehículo, equipo, escritorio o espacio docente.

## Crear una reserva de prueba

Compruebe zona y sala, rechazo de solapamiento, edición por el creador, gestión
administrativa y notificaciones. Elimine después la prueba.

## Revisar la instalación

En **Ayuda**, compruebe versión 1.12.2, base, autenticación, sesión, hora, zona
de la sala y extensiones PHP.

Lea también:

- [Seguridad](../operations/security.md)
- [Usuarios y permisos](../admin-guide/users-and-permissions.md)
- [Políticas de reserva](../admin-guide/booking-policies.md)
- [Notificaciones por correo](../admin-guide/email.md)
