# Usuaris i permisos

MRBS utilitza tres nivells d'accés:

| Nivell | Significat | Capacitats típiques |
| --- | --- | --- |
| 0 | Usuari desconegut | Veure informació permesa al públic |
| 1 | Usuari autenticat | Crear reserves i gestionar les reserves pròpies |
| 2 | Administrador | Gestionar aules, àrees, usuaris i reserves d'altres usuaris |

Els permisos exactes depenen de la configuració d'autenticació, sessió i política de reserves.

## Usuaris de bases de dades

Amb el mètode d'autenticació predeterminat `db`, els usuaris i els nivells d'accés s'emmagatzemen a la base de dades d'MRBS i es gestionen mitjançant la interfície d'administració d'usuaris.

Els administradors poden crear usuaris, canviar els nivells d'accés, restablir contrasenyes i gestionar camps de perfil protegits.

Els administradors d’usuaris no poden editar comptes amb un nivell d’accés superior al seu.

[Autenticació mitjançant la base de dades](../authentication/database.md) ·
`$auth['db']['unique_email']`

## Usuaris externs

Amb LDAP, SAML, WordPress, Joomla o un altre proveïdor extern, les credencials es gestionen fora de MRBS. MRBS encara necessita una manera d'identificar els administradors, normalment mitjançant la configuració, grups externs, rols o atributs.

No creeu credencials locals duplicades quan el proveïdor extern sigui el sistema de referència.

## Administradors d'àrea i d'aula

Els contactes de l'àrea i de l'aula poden rebre notificacions i, segons la política, gestionar les reserves dels seus recursos. Utilitzeu aquestes funcions per delegar el treball diari sense concedir l'administració de tot el sistema.

## Restringir les capacitats

MRBS 1.14.2 inclou paràmetres per restringir:

- accés públic;
- qui pot crear reserves;
- reserves recurrents, de diversos dies o de diverses aules;
- copiar les reserves d'altres usuaris;
- visibilitat d'altres usuaris i registrants;
- registre en nom d'un altre usuari;
- exempcions de l'administrador de la política de reserves; i
- tipus de reserva reservats als administradors.

Reviseu aquests controls junts en lloc d'activar-los de manera aïllada.

## Principi de privilegis mínims

- Mantingueu reduït el nombre d'administradors del sistema.
- Utilitzeu comptes d'administrador i normals separats quan sigui pràctic.
- Elimineu l'accés ràpidament quan canviïn les responsabilitats.
- Protegiu el restabliment de la contrasenya i la configuració del correu electrònic.
- Proveu les vistes públiques i les vistes autenticades per separat.
