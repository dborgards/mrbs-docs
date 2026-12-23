# Mehrere Sites

Der Multisite-Modus lässt eine MRBS-Codeinstallation mehrere logisch getrennte
Sites bedienen.

```php
$multisite = true;
```

Jede Site besitzt ein Konfigurationsverzeichnis:

```text
sites/
└── example/
    └── config.inc.php
```

Auswahl über die Query-Zeichenkette:

```text
https://rooms.example.org/?site=example
```

Für `site` einen einzelnen Verzeichnisnamen angeben. Bei `.`, `..` oder Namen
mit `/`, `\` oder einem Nullbyte antwortet MRBS mit HTTP 403.

## Isolationsmodell

Mindestens ein eigenes Tabellenpräfix pro Site:

```php
$db_tbl_prefix = 'example_';
```

Die Site-Konfiguration kann auch Theme, Authentifizierung, E-Mail und weitere
Einstellungen überschreiben.

!!! warning

    Multisite teilt Anwendungscode und bietet keine starke Mandantentrennung.
    Konfigurationsfehler oder Schwachstellen können mehrere Sites betreffen.
    Für stärkere Isolation getrennte Installationen verwenden.

## Betrieb

- Tabellen und Konfiguration jeder Site sichern.
- Upgrades für alle Sites gemeinsam ausführen.
- Authentifizierung pro Site getrennt testen.
- Prüfen, dass erzeugte Links die Site-Auswahl behalten.
- Kioskmodus und öffentliche Berichte in jedem Kontext prüfen.
- Tabellenpräfixe gegen versehentliche siteübergreifende Wartung dokumentieren.

Die WordPress-Multisite-Authentifizierung wird von MRBS 1.14.2 nicht unterstützt.

[Passwort zurücksetzen](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
