# Camps personalitzats

MRBS 1.12.2 pot descobrir columnes de base de dades addicionals i utilitzar-les com a camps per a reserves, sales i usuaris. Per tant, els camps personalitzats són extensions d'esquema, no configuracions que creen columnes automàticament.

!!! warning "Fer una còpia de seguretat primer"

    Feu una còpia de seguretat de la base de dades i proveu el canvi en una instància que no sigui de producció. Les actualitzacions de MRBS no creen, migren ni eliminen columnes específiques del lloc.

## On s'admeten camps personalitzats

| Taula de base de dades | Propòsit | Norma important |
| --- | --- | --- |
| `entry` | Dades addicionals per a una reserva individual | Afegiu la columna idèntica a `repeat` |
| `repeat` | Dades de la plantilla per a una reserva recurrent | Mantenir el nom, el tipus, la longitud, la nul·litat i el valor predeterminat idèntics a `entry` |
| `room` | Habitacions addicionals o propietats de recursos | Mostrat i editat amb les dades de la sala |
| `users` | Dades addicionals del perfil d'usuari | S'utilitza només amb l'autenticació de la base de dades |

An `entry` columna sense idèntica `repeat` columna fa que les operacions de reserva recurrents fallin. Tracta la parella com un canvi d'esquema.

Utilitzeu només lletres, números i guions baixos en el nom d'una columna. Per a la compatibilitat amb PostgreSQL, comenceu-lo amb una lletra o un guió baix. Preferiu noms estables en minúscules, com ara `participant_count` o `catering`.

## Tipus de bases de dades compatibles

| tipus SQL | Control MRBS |
| --- | --- |
| `TEXT` | Text de diverses línies |
| `VARCHAR` | Entrada de text o text de diverses línies, segons la seva longitud màxima |
| `DATE` | Entrada de data |
| `DECIMAL` / `NUMERIC` | Introducció de números |
| `INT` | Entrada de nombre enter |
| `SMALLINT` / `TINYINT` | Casilla de selecció, interpretada com un valor booleà |

Ús `SMALLINT` per a camps personalitzats booleans a PostgreSQL i `TINYINT` a MySQL. Altres tipus de columnes no són compatibles amb la gestió automàtica de camps personalitzats.

## Afegiu un camp a l'esquema

Els exemples assumeixen el valor predeterminat `mrbs_` prefix de taula. Substituïu-lo si `$db_tbl_prefix` té un altre valor.

### Camp de reserva

Aquest exemple afegeix una opció de càtering opcional:

```sql
ALTER TABLE mrbs_entry
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;

ALTER TABLE mrbs_repeat
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;
```

Ambdues declaracions funcionen amb MySQL i PostgreSQL. Verifiqueu les definicions resultants a les dues taules abans d'obrir el formulari de reserva.

### Casilla de selecció de l'habitació

=== "MySQL"

    ```sql
    ALTER TABLE mrbs_room
      ADD COLUMN coffee_machine TINYINT NOT NULL DEFAULT 0;
    ```

=== "PostgreSQL"

    ```sql
    ALTER TABLE mrbs_room
      ADD COLUMN coffee_machine SMALLINT NOT NULL DEFAULT 0;
    ```

A MRBS 1.12.2, el valor predeterminat de la base de dades s'utilitza quan es crea una fila nova. Trieu els valors predeterminats deliberadament, especialment per als camps obligatoris i les caselles de selecció.

## Doneu al camp una etiqueta traduïda

Sense una substitució, MRBS deriva l'etiqueta del nom de la columna. Definiu una etiqueta per idioma actiu en `config.inc.php`:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';
```

Per a un `entry`/`repeat` parell, definir només `entry.catering`; no `repeat.catering` cal un testimoni. Els camps de sala i d'usuari utilitzen fitxes com ara `room.coffee_machine` i `users.phone`.

Vegeu [Text i traduccions](text-and-translations.md) per a substitucions de vocabulari, fitxers d'idioma i pàgines d'ajuda traduïdes.

## Trieu el comportament d'entrada

### Opcions fixes

`$select_options` substitueix l'entrada lliure per una llista de selecció:

```php
$select_options['entry.catering'] = array(
    ''  => 'Please select',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);
```

Per a una matriu associativa, MRBS emmagatzema la clau (`c`) i mostra, cerca i informa el valor (`Coffee`). Això permet canviar el text sense reescriure les dades emmagatzemades.

Eviteu les claus que només consten de dígits: PHP converteix les claus de cadena semblants a nombres enters en nombres enters, de manera que MRBS pot interpretar la matriu com a indexada. Incloeu una opció buida quan una selecció obligatòria ha de començar sense seleccionar.

`$select_options` és compatible `entry.name`, `entry.description`, costum `entry` camps i costums `users` camps. Els subtítols de les opcions configurades són cadenes de tot el lloc; l'etiqueta del camp es pot traduir amb `$vocab_override`.

### Suggeriments amb entrada lliure

Ús `$datalist_options` per a suggeriments tot acceptant un altre valor:

```php
$datalist_options['entry.catering'] = array(
    'Coffee',
    'Sandwiches',
    'Hot lunch',
);
```

Admet els mateixos camps que `$select_options`. Amb les llistes de dades associatives, la clau emmagatzemada pot sorprendre als usuaris, així que proveu el comportament abans d'utilitzar-la.

## Camps obligatoris, privats i validats

Feu que un camp sigui obligatori a tot arreu:

```php
$is_mandatory_field['entry.catering'] = true;
```

O només a les àrees amb els ID de la base de dades 1 i 3:

```php
$is_mandatory_field['entry.catering'] = array(1, 3);
```

Les normes obligatòries específiques de l'àrea només s'apliquen a `entry` camps. S'ha de marcar una casella de selecció obligatòria abans de l'enviament.

S'admeten camps personalitzats privats `entry` i `users`:

```php
$is_private_field['entry.internal_notes'] = true;
$is_private_field['users.phone'] = true;
```

Això només protegeix el valor quan les reserves privades estan habilitades i configurades. Prova tots els rols rellevants; no utilitzeu la privadesa de la interfície d'usuari com a substitut de minimitzar les dades sensibles.

Actualment, la validació del patró es limita a personalitzar `users` camps de text:

```php
$pattern['users.zip_code'] = '^[0-9]{5}(?:-[0-9]{4})?$';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a ZIP code such as 12345 or 12345-6789';
```

Els camps de text d'entrada poden tenir marcadors de posició traduïts:

```php
$vocab_override['en']['entry.catering.placeholder'] =
    'State allergies or special requirements';
```

Els patrons del costat del client milloren els comentaris, però no converteixen un camp en un lloc segur per a secrets o marques no fiables.

## Control de l'ordre del camp

Col·loqueu els camps de reserva de manera explícita a les pàgines de creació i visualització:

```php
$edit_entry_field_order = array(
    'name',
    'catering',
    'description',
);
```

Els camps no llistats s'afegeixen en el seu ordre normal. Els camps personalitzats també es poden col·locar al formulari de cerca d'informes:

```php
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
    'roommatch',
);
```

## Exemple complet

Després d'afegir `catering` a les dues taules de reserva:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';

$select_options['entry.catering'] = array(
    ''  => '—',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);

$is_mandatory_field['entry.catering'] = array(1, 3);
$edit_entry_field_order = array('name', 'catering', 'description');
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
);
```

Els subtítols de les opcions d'aquest exemple segueixen sent els mateixos en tots els idiomes de la IU. Si els subtítols d'opcions traduïts són un requisit, dissenyeu i proveu una extensió específica del lloc en lloc d'assumir `$select_options` els tradueix automàticament.

## Canviar, eliminar i actualitzar

Abans d'escurçar una columna o canviar-ne el tipus, inspeccioneu els valors existents i proveu la conversió. Abans d'eliminar un camp, elimineu les seves referències de configuració, implementeu aquest canvi, confirmeu que l'aplicació funciona i només aleshores deixeu anar la columna mitjançant el procés normal de canvi de base de dades. Per als camps de reserva, canvieu tots dos `entry` i `repeat`.

Enregistreu cada columna personalitzada a la documentació d'operacions del lloc i torneu-la a comprovar després de cada actualització de MRBS. Els scripts d'esquema MRBS estàndard no són propietaris d'aquestes columnes.

## Llista de verificació

- `entry` i `repeat` les definicions són idèntiques per a cada camp de reserva.
- Crear, editar, visualitzar, copiar i suprimir una reserva funciona.
- Es poden editar correctament una sèrie recurrent i una ocurrència.
- Els valors predeterminats de la base de dades s'apliquen als registres nous.
- El comportament obligatori, privat, de selecció, llista de dades i validació funciona per rol i àrea.
- Les etiquetes apareixen en tots els idiomes configurats.
- La cerca, els informes, el correu electrònic, l'exportació del calendari i la importació/exportació mostren valors segurs.
- L'administració de sales i d'usuaris només mostren els camps previstos.
- Els procediments de còpia de seguretat i restauració inclouen l'esquema ampliat.