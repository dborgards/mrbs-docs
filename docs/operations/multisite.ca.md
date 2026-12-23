# Multilloc

El mode multilloc permet que una única instal·lació del codi d'MRBS serveixi diversos llocs separats lògicament.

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

Indiqueu un sol nom de directori a `site`. MRBS retorna HTTP 403 per a `.`, `..` o noms que continguin `/`, `\` o un byte nul.

## Model d'aïllament

Cada lloc hauria d'utilitzar el seu propi prefix de taula com a mínim:

```php
$db_tbl_prefix = 'example_';
```

La configuració del lloc també pot substituir el tema, l'autenticació, el correu i altres paràmetres.

!!! warning

    El mode multilloc comparteix el codi de l'aplicació; no proporciona un aïllament robust entre llocs. Un error de configuració o una vulnerabilitat de l'aplicació pot afectar més d'un lloc. Utilitzeu desplegaments separats quan necessiteu un aïllament més estricte.

## Consideracions operatives

- Feu una còpia de seguretat de les taules i de la configuració de cada lloc.
- Apliqueu actualitzacions a tots els llocs junts perquè comparteixen codi.
- Proveu l'autenticació per separat per a cada lloc.
- Assegureu-vos que els enllaços generats conserven la selecció del lloc.
- Verifiqueu el mode de quiosc i els informes públics en cada context del lloc.
- Documenteu els prefixos de les taules per evitar operacions de manteniment accidentals entre llocs.

La integració d'MRBS 1.14.2 no admet l'autenticació multilloc de WordPress.

[Restableix la contrasenya](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
