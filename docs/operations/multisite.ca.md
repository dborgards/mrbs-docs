# Multilloc

El mode multilloc permet que una instal·lació de codi MRBS serveixi diversos llocs lògicament separats.

```php
$multisite = true;
```

Cada lloc té un directori de configuració:

```text
sites/
└── example/
    └── config.inc.php
```

Els llocs es seleccionen mitjançant la cadena de consulta:

```text
https://rooms.example.org/?site=example
```

## Model d'aïllament

Cada lloc hauria d'utilitzar el seu propi prefix de taula com a mínim:

```php
$db_tbl_prefix = 'example_';
```

La configuració del lloc també pot substituir el tema, l'autenticació, el correu i altres paràmetres.

!!! warning

    Multisite és un codi d'aplicació compartit, no un fort aïllament de l'inquilí. Un error de configuració o una vulnerabilitat d'aplicació pot afectar més d'un lloc. Utilitzeu desplegaments separats quan es requereixi un aïllament més fort.

## Consideracions operatives

- Feu una còpia de seguretat de les taules i de la configuració de cada lloc.
- Apliqueu actualitzacions a tots els llocs junts perquè comparteixen codi.
- Proveu l'autenticació per separat per a cada lloc.
- Assegureu-vos que els enllaços generats conserven la selecció del lloc.
- Verifiqueu el mode de quiosc i els informes públics en cada context del lloc.
- Prefixos de taula de document per evitar el manteniment accidental entre llocs.

L'autenticació multilloc de WordPress no és compatible amb la integració MRBS 1.12.2.