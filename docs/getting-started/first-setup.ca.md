# Primera configuració

Completeu aquests passos abans d'obrir MRBS als usuaris habituals.

## Creeu el primer administrador

El mètode d'autenticació predeterminat és `db`. En una nova instal·lació, MRBS us demana que creeu el primer compte d'administrador.

Utilitzeu un compte únic amb una contrasenya segura. Creeu comptes independents que no siguin d'administrador per a les reserves normals en lloc d'utilitzar el compte d'administrador per al treball diari.

Si heu seleccionat un altre backend d'autenticació, definiu la seva assignació d'administrador abans de continuar. Vegeu [Autenticació](../authentication/index.md).

## Crea una àrea

An **zona** sales de grups que comparteixen una ubicació, un horari o una política de reserves. Alguns exemples inclouen un edifici, una oficina, un campus o una col·lecció d'equips.

1. Inicieu la sessió com a administrador.
2. Obert **Habitacions**.
3. Afegeix una àrea.
4. Establiu la seva zona horària, l'horari d'obertura, la resolució horària i la política de reserves.
5. Salva la zona.

Els paràmetres d'àrea emmagatzemats a la base de dades s'apliquen a aquesta àrea. Canvis a `areadefaults.inc.php` o substitucions equivalents només afecten les àrees creades posteriorment.

## Crea una habitació

Cada recurs reservable es representa com una sala.

1. Obriu la zona des de **Habitacions**.
2. Afegeix una habitació.
3. Doneu-li un nom i una descripció clars.
4. Afegiu dades de contacte o una adreça d'administrador si cal.
5. Guarda l'habitació.

Les sales poden representar més que sales de reunions físiques, com ara vehicles, equipaments, escriptoris o espais d'ensenyament.

## Feu una reserva de prova

Obriu una visualització del calendari, trieu una franja horària disponible i creeu una reserva de prova breu. Comproveu que:

- la reserva apareix a l'habitació i la zona horària esperades;
- es rebutja una altra reserva superposada;
- el creador pot editar o eliminar la reserva;
- un administrador pot gestionar-ho; i
- els destinataris de correu electrònic configurats reben un missatge.

Suprimeix la reserva de prova quan s'hagi completat la verificació.

## Reviseu la instal·lació

Com a administrador, obre **Ajuda** i confirmeu:

- MRBS informa la versió 1.12.2;
- el sistema de base de dades esperat està connectat;
- els mètodes d'autenticació i sessió previstos estan actius;
- l'hora del servidor i la zona horària de la sala són correctes; i
- es carreguen les extensions PHP necessàries.

Després revisa:

- [Seguretat](../operations/security.md)
- [Usuaris i permisos](../admin-guide/users-and-permissions.md)
- [Polítiques de reserves](../admin-guide/booking-policies.md)
- [Notificacions per correu electrònic](../admin-guide/email.md)