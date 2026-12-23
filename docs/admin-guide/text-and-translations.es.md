# Textos y traducciones

MRBS separa el vocabulario de la interfaz, los textos propios del sitio, las
páginas de ayuda y este manual MkDocs. Usar el nivel correcto facilita las
actualizaciones.

| Tarea | Ubicación correcta |
| --- | --- |
| Cambiar una etiqueta en esta instalación | `$vocab_override` en `config.inc.php` |
| Añadir o mejorar un idioma de la interfaz MRBS | `web/lang/lang.<idioma>` |
| Traducir o adaptar la ayuda de la aplicación | `web/site_faq/site_faq_<idioma>.html` |
| Traducir este manual | Archivo con sufijo de idioma dentro de `docs/` |

## Sustituir textos de un sitio

No se debe editar un archivo de idioma distribuido solo para cambiar «Sala» o
el título. Se busca la clave en `web/lang/lang.en` y se sustituye:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

El orden siempre es idioma y luego clave: `$vocab_override[LANG][TOKEN]`.

Ejemplos de claves propias del sitio:

```php
$vocab_override['es']['room.coffee_machine'] = 'Cafetera';
$vocab_override['es']['entry.catering'] = 'Catering';
$vocab_override['es']['entry.description.placeholder'] =
    'Añada información para el equipo de la sala';
$vocab_override['es']['users.zip_code.oninvalid'] =
    'Introduzca un código postal válido';
$vocab_override['es']['type.C'] = 'Reserva de cliente';
```

Véase [Campos personalizados](custom-fields.md). Las descripciones de tipos de
reserva usan `type.X`, donde `X` es el código configurado.

Las sustituciones sobreviven a una actualización porque están en la
configuración local. Aun así, hay que revisarlas si una versión cambia el
sentido o el contexto de la clave original.

## Conservar los marcadores

Los textos pueden contener marcadores `printf` como `%s`, `%d` o formas
posicionales como `%1$d`. Hay que conservar todos los marcadores y sus tipos.
Solo las formas posicionales permiten reordenar argumentos.

También deben conservarse los fragmentos HTML intencionados, la puntuación
significativa y los espacios necesarios. Probar los textos con cero, uno y
varios elementos.

Usar MessageFormatter para los plurales e incluir `other` en cada patrón. Sin
`intl` solo se dispone de `one` para 1 y `other`.

Los límites de reserva, el número de inscritos y el restablecimiento de
contraseñas ahora usan MessageFormatter. Los formatos antiguos de `sprintf` en
`$vocab_override` siguen funcionando, pero generan un aviso de obsolescencia al
recibir valores con nombre.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Los mensajes de importación sobre áreas y salas nuevas y el número de eventos
usan ahora MessageFormatter. La sintaxis de apóstrofos de ICU funciona también
sin `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Elegir el idioma de ejecución

De forma predeterminada, MRBS usa el idioma del navegador:

```php
$disable_automatic_language_changing = false;
```

Para imponer un idioma:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'es';
```

El valor debe coincidir con un archivo `web/lang/lang.*`.
En la selección automática, la configuración regional tiene prioridad sobre el
navegador. Un idioma fijo tiene prioridad sobre ambos.

```php
$override_locale = 'es-ES';
$cli_language = 'es';
```

El sistema operativo del servidor debe admitir `$override_locale`.
`$cli_language` se aplica a comandos sin navegador. Para diagnosticar,
`$language_debug = true` escribe información de idioma y configuración regional
en el registro de errores; debe desactivarse después.

## Añadir o mantener un idioma

El inglés es la referencia y el idioma de reserva. Para el código detectado
`xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Después:

1. Conservar la línea inicial de PHP y todas las claves `$vocab`.
2. Traducir los valores, no los nombres de clave.
3. Guardar el archivo como UTF-8.
4. No usar entidades HTML salvo `&nbsp;`; escribir directamente caracteres UTF-8.
5. Conservar los marcadores de sustitución y el marcado intencionado.
6. Validar la sintaxis PHP.

```console
php -l web/lang/lang.xx
```

Si falta un texto, MRBS consulta el idioma predeterminado antes del inglés. Las
sustituciones locales tienen prioridad.

`$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Comprobar que está completo

Elimine cualquier copia antigua de `checklang.php` del directorio web.

Ejecute `check_language.php` en una copia de prueba. Solo pueden acceder los
administradores incluidos en `$auth['check_language_users']`.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Seleccione el idioma y simule la actualización de los archivos. Revise las claves
duplicadas antes de guardar los cambios. La actualización guarda el original como
`lang.xx.old`.

## Traducir la ayuda de la aplicación

La ayuda no procede de `$vocab`, sino de archivos separados:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Se selecciona el sufijo sin guion bajo:

```php
$faqfilelang = 'es';
```

Valores antiguos como `'_es'` siguen aceptándose, pero están obsoletos. Este
ajuste es independiente del idioma del navegador. Las modificaciones locales
de archivos FAQ deben documentarse y combinarse durante cada actualización.

## Traducir este manual

El sitio de documentación usa sufijos:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

El inglés es el idioma de reserva de la documentación. Estos archivos no
modifican la interfaz MRBS ni su página de ayuda.

## Flujo resistente a actualizaciones

1. Guardar los textos propios del sitio en `$vocab_override`.
2. Inventariar los archivos de idioma y FAQ mantenidos localmente.
3. Comparar el `lang.en` nuevo y el anterior para detectar claves añadidas o modificadas.
4. Ejecutar `php -l` en cada archivo de idioma cambiado.
5. Ejecutar `check_language.php` en una instancia de desarrollo protegida.
6. Revisar por separado los cambios de FAQ.
7. Probar todos los idiomas activos antes del despliegue.

## Lista de comprobación

- La detección del navegador y el idioma impuesto eligen el valor esperado.
- Las claves ausentes vuelven a un inglés comprensible.
- Navegación, formularios, errores, aprobaciones y administración se muestran bien.
- `%s`, `%d` y los marcadores posicionales reciben los valores correctos.
- Fechas, horas, días y zonas horarias usan la configuración regional prevista.
- Correos, informes, exportaciones y comandos usan el idioma esperado.
- Campos personalizados, tipos, textos indicativos y errores de validación están traducidos.
- La ayuda usa el archivo `site_faq` esperado.
- Los registros no conservan depuración de idioma ni datos sensibles.
