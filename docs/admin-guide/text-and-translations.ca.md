# Text i traduccions

MRBS separa el vocabulari de l'aplicació, la redacció específica del lloc, les pàgines d'ajuda i aquest manual de MkDocs. Trieu la capa correcta perquè les actualitzacions siguin gestionables.

| Tasca | Localització correcta |
| --- | --- |
| Canvieu el nom d'una etiqueta per a una instal·lació | `$vocab_override` en `config.inc.php` |
| Afegiu o milloreu un idioma d'interfície d'usuari MRBS | `web/lang/lang.<language>` |
| Tradueix o personalitza la pàgina d'ajuda de l'aplicació | `web/site_faq/site_faq_<language>.html` |
| Tradueix aquest manual | Un fitxer amb sufix d'idioma a continuació `docs/` |

## Substituïu la redacció d'un lloc

No editeu un fitxer d'idioma enviat només per canviar el nom de "Sala" o canviar el títol del lloc. Trobeu el testimoni `web/lang/lang.en`, després anul·la-lo:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

L'ordre de l'índex és sempre l'idioma, després el testimoni: `$vocab_override[LANG][TOKEN]`.

Els testimonis útils definits pel lloc inclouen:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

Les fitxes de camp personalitzat es descriuen a [Camps personalitzats](custom-fields.md). Ús de descripcions de tipus de reserva `type.X`, on `X` és el codi de tipus configurat.

Les substitucions sobreviuen a una actualització perquè viuen a la configuració del lloc. Torneu a comprovar el seu significat si una versió canvia el testimoni original o el seu context.

## Conservar els marcadors de substitució

Les cadenes d'idioma poden contenir `printf` marcadors com ara `%s`, `%d`, o formes posicionals com ara `%1$d`. Preserveu cada marcador i el seu tipus. Una traducció només pot reordenar els arguments amb la forma posicional.

Preserveu també els fragments HTML deliberats, la semàntica de puntuació i els espais circumdants. Proveu les cadenes amb recomptes de zero, un i molts si escau.

## Seleccioneu l'idioma d'execució

Per defecte, MRBS tria un idioma al navegador:

```php
$disable_automatic_language_changing = false;
```

Per forçar un idioma:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

El testimoni ha de coincidir amb un disponible `web/lang/lang.*` fitxer. La selecció de la configuració regional per a dates i hores es pot substituir per separat:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` també ha de ser compatible amb el sistema operatiu del servidor. `$cli_language` controla les ordres que s'executen fora del navegador. Per al diagnòstic, `$language_debug = true` escriu informació sobre l'idioma i la configuració regional al registre d'errors; torneu a desactivar-lo després de resoldre el problema.

## Afegir o mantenir un idioma d'aplicació

El fitxer anglès és la referència i la alternativa. Per crear un llenguatge el testimoni detectat és `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Llavors:

1. Mantingueu la línia d'obertura de PHP i totes `$vocab` clau.
2. Tradueix valors de cadena, no noms de testimoni.
3. Deseu el fitxer com a UTF-8.
4. No utilitzeu entitats HTML excepte `&nbsp;`; escriu caràcters UTF-8 directament.
5. Preserveu els marcadors de substitució i el marcatge intencionat.
6. Valideu la sintaxi PHP.

```console
php -l web/lang/lang.xx
```

MRBS carrega primer la referència en anglès i després l'idioma seleccionat, de manera que els testimonis que falten tornen a l'anglès.

### Comproveu la integritat

`checklang.php` compara fitxers d'idioma amb `lang.en`. Per a una instància de desenvolupament, col·loqueu-la o mantingueu-la al directori web MRBS i obriu:

```text
https://example.invalid/mrbs/checklang.php?lang[]=xx
```

Sense una selecció d'idioma, ofereix tots els fitxers d'idioma instal·lats. La funció d'actualització opcional escriu fitxers i, per tant, requereix accés d'escriptura; evitar això en la producció i la revisió dels canvis generats. Restringeix o elimina aquesta utilitat de desenvolupament d'un desplegament públic quan s'hagi completat la comprovació.

Comprovació de sintaxi i `checklang.php` captar problemes diferents: utilitzar tots dos.

## Tradueix la pàgina d'ajuda de l'aplicació

El text d'ajuda no prové de `$vocab`. S'emmagatzema per separat:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Seleccioneu el sufix sense guió baix:

```php
$faqfilelang = 'de';
```

Valors més antics com ara `'_de'` s'accepten per compatibilitat, però estan obsolets. La configuració és independent de l'idioma del navegador, així que comproveu que les preguntes freqüents seleccionades coincideixin amb el públic al qual es dirigeix. Les edicions locals als fitxers de preguntes freqüents enviades s'han d'enregistrar i tornar a aplicar o combinar durant una actualització.

## Tradueix aquest manual

El lloc web de documentació utilitza fitxers de sufixos:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

L'anglès és el recurs de documentació. Aquests fitxers no afecten la interfície d'usuari de l'aplicació MRBS ni la seva pàgina d'ajuda.

## Flux de treball segur per a l'actualització

1. Col·loqueu una redacció només del lloc `$vocab_override`.
2. Manteniu una llista d'idiomes locals i fitxers de preguntes freqüents.
3. Compara un nou `lang.en` amb la versió anterior per als fitxes afegits o canviats.
4. Corre `php -l` a cada fitxer d'idioma canviat.
5. Corre `checklang.php` en una instància de desenvolupament restringit.
6. Reviseu els canvis de les PMF per separat.
7. Proveu tots els idiomes actius abans del desplegament.

## Llista de verificació

- La detecció del navegador i la predeterminada forçada seleccionen l'idioma esperat.
- Les fitxes que falten tornen a un anglès comprensible.
- Les pàgines de navegació, formularis, errors, aprovacions i administració es mostren correctament.
- `%s`, `%d`, i els marcadors de posició reben els valors correctes.
- Les dates, hores, dies laborables i zones horàries utilitzen la configuració regional prevista.
- Els assumptes i cossos del correu electrònic, els informes, les exportacions i els treballs de línia d'ordres utilitzen l'idioma previst.
- Es tradueixen camps personalitzats, tipus de reserva, marcadors de posició i missatges de validació.
- La pàgina d'ajuda utilitza l'esperat `site_faq` fitxer.
- Els registres no contenen cap depuració de llenguatge persistent ni valors de formulari sensibles.