# Primera configuració

Completeu aquests passos abans d'obrir MRBS als usuaris habituals.

## Creeu el primer administrador

El mètode d'autenticació predeterminat és `db`. En una nova instal·lació, MRBS us demana que creeu el primer compte d'administrador.

Utilitzeu un compte únic amb una contrasenya segura. Creeu comptes independents que no siguin d'administrador per a les reserves normals en lloc d'utilitzar el compte d'administrador per al treball diari.

Si heu seleccionat un altre sistema d'autenticació, definiu-ne l'assignació d'administradors abans de continuar. Vegeu [Autenticació](../authentication/index.md).

## Creació d'una àrea

Una **àrea** agrupa les aules que comparteixen una ubicació, un horari o una política de reserves. Pot representar, per exemple, un edifici, una oficina, un campus o un conjunt d'equipaments.

1. Inicieu la sessió com a administrador.
2. Obriu **Aules**.
3. Afegiu una àrea.
4. Establiu la seva zona horària, l'horari d'obertura, la resolució horària i la política de reserves.
5. Deseu l'àrea.

Els paràmetres d'àrea emmagatzemats a la base de dades s'apliquen a aquella àrea. Els canvis a `areadefaults.inc.php` o les substitucions equivalents només afecten les àrees que es creïn més endavant.

## Creeu una aula

Cada recurs reservable es representa com una aula.

1. Obriu l'àrea des de **Aules**.
2. Afegiu una aula.
3. Doneu-li un nom i una descripció clars.
4. Afegiu dades de contacte o una adreça d'administrador si cal.
5. Deseu l'aula.

Les aules poden representar més que sales de reunions físiques; per exemple, vehicles, equipaments, escriptoris o espais docents.

## Feu una reserva de prova

Obriu una visualització del calendari, trieu una franja horària disponible i creeu una reserva de prova breu. Comproveu que:

- la reserva apareix a l'aula i a la zona horària esperades;
- es rebutja una altra reserva superposada;
- el creador pot editar o eliminar la reserva;
- un administrador pot gestionar-ho; i
- els destinataris de correu electrònic configurats reben un missatge.

Suprimeix la reserva de prova quan s'hagi completat la verificació.

## Revisió de la instal·lació

Com a administrador, obriu **Ajuda** i confirmeu que:

- MRBS informa la versió 1.12.2;
- el sistema de base de dades esperat està connectat;
- els mètodes d'autenticació i sessió previstos estan actius;
- l'hora del servidor i la zona horària de l'aula són correctes; i
- es carreguen les extensions PHP necessàries.

A continuació, reviseu:

- [Seguretat](../operations/security.md)
- [Usuaris i permisos](../admin-guide/users-and-permissions.md)
- [Polítiques de reserves](../admin-guide/booking-policies.md)
- [Notificacions per correu electrònic](../admin-guide/email.md)
