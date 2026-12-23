# Meerdere locaties

In multisite-modus kan één installatie van de MRBS-code meerdere logisch gescheiden sites bedienen.

```php
$multisite = true;
```

Elke site heeft een configuratiemap:

```text
sites/
└── example/
    └── config.inc.php
```

Sites worden geselecteerd met behulp van de queryreeks:

```text
https://rooms.example.org/?site=example
```

Geef voor `site` één mapnaam op. MRBS retourneert HTTP 403 bij `.`, `..` of namen met `/`, `\` of een nulbyte.

## Isolatiemodel

Elke site moet minimaal zijn eigen tabelvoorvoegsel gebruiken:

```php
$db_tbl_prefix = 'example_';
```

Siteconfiguratie kan ook thema-, authenticatie-, e-mail- en andere instellingen overschrijven.

!!! warning

    Multisite is gedeelde applicatiecode, geen sterke tenantisolatie. Een configuratiefout of een kwetsbaarheid in een applicatie kan gevolgen hebben voor meer dan één site. Gebruik afzonderlijke implementaties waar sterkere isolatie vereist is.

## Operationele overwegingen

- Maak een back-up van de tabellen en configuratie van elke site.
- Pas upgrades toe op alle sites samen omdat ze code delen.
- Test de authenticatie afzonderlijk voor elke site.
- Zorg ervoor dat gegenereerde links de siteselectie behouden.
- Controleer de kioskmodus en openbare rapporten in elke sitecontext.
- Documenteer tabelvoorvoegsels om onbedoeld onderhoud tussen locaties te voorkomen.

WordPress multisite-authenticatie wordt niet ondersteund door de MRBS 1.14.2-integratie.

[Wachtwoord opnieuw instellen](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
