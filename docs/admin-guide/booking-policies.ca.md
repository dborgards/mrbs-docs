# Polítiques de reserves

La política de reserves es configura principalment per àrea. Utilitzeu-la per aplicar les regles operatives en comptes de confiar que els usuaris les recordin.

## Límits temporals

Les àrees poden definir:

- avís mínim i màxim per crear una reserva;
- avís mínim i màxim per eliminar una reserva;
- durada màxima de la reserva;
- data de reserva més primerenca i més recent permesa;
- dies laborables i festius permesos; i
- quan la reserva s'obre en mode període.

## Límits d'ús

MRBS pot limitar el nombre de reserves d'un usuari o el temps total reservat durant un dia, setmana, mes, any o totes les reserves futures.

Hi ha límits per àrea i límits globals. Documenteu la política resultant per als usuaris, especialment quan se n'apliquin diversos alhora.

## Reserves simultànies

De manera predeterminada, una aula no pot contenir reserves superposades. Una política addicional pot impedir que un usuari mantingui reserves simultànies en diverses aules o àrees.

## Aprovació

Quan l'aprovació està activada, els administradors responsables revisen les reserves abans d'aprovar-les. Configureu els destinataris de les notificacions i verifiqueu que les reserves pendents siguin visibles per a les persones adequades.

## Comportament de l'administrador

Els administradors tradicionalment obvien algunes polítiques. MRBS 1.13.3 inclou una configuració perquè els administradors també compleixin la política de reserves.

Utilitzeu-ho quan la política representi una restricció operativa o de seguretat real en lloc d'una regla de conveniència.

## Exempcions de polítiques

Els tipus de reserva específics poden estar exempts dels límits seleccionats. Manteniu les exempcions limitades i documenteu per què existeixen.

El formulari torna a comprovar la durada màxima quan canvia el tipus de reserva. Definiu les excepcions per separat per a hores i períodes.

```php
$exempt_types['max_duration_secs'] = ['A'];
$exempt_types['max_duration_periods'] = ['B'];
```

## Prova dels casos límit

Per a cada regla important, proveu:

- exactament al límit permès;
- just fora del límit;
- una sèrie recurrent;
- una reserva de diversos dies;
- un usuari normal;
- un administrador; i
- una reserva moguda entre zones.
