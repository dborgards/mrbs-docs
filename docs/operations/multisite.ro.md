# Multisite

Modul multisite permite unei singure instalări a codului MRBS să deservească mai multe site-uri separate logic.

```php
$multisite = true;
```

Fiecare site are un director de configurare:

```text
sites/
└── example/
    └── config.inc.php
```

Site-urile sunt selectate folosind șirul de interogare:

```text
https://rooms.example.org/?site=example
```

Indicați un singur nume de director pentru `site`. MRBS returnează HTTP 403 pentru `.`, `..` sau nume care conțin `/`, `\` ori un octet nul.

## Model de izolare

Fiecare site ar trebui să folosească cel puțin propriul prefix de tabel:

```php
$db_tbl_prefix = 'example_';
```

Configurarea site-ului poate suprascrie, de asemenea, tema, autentificarea, e-mailul și alte setări.

!!! warning

    Multisite este un cod de aplicație partajat, nu o izolare puternică a chiriașilor. O eroare de configurare sau o vulnerabilitate a aplicației poate afecta mai mult de un site. Utilizați implementări separate unde este necesară o izolare mai puternică.

## Considerații operaționale

- Faceți copii de rezervă pentru tabelele și configurația fiecărui site.
- Aplicați actualizări pentru toate site-urile împreună, deoarece acestea partajează cod.
- Testați autentificarea separat pentru fiecare site.
- Asigurați-vă că linkurile generate păstrează selecția site-ului.
- Verificați modul chioșc și rapoartele publice în contextul fiecărui site.
- Prefixele tabelului de documente pentru a evita întreținerea accidentală între site-uri.

Autentificarea multisite WordPress nu este acceptată de integrarea MRBS 1.14.2.

[Resetarea parolei](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
