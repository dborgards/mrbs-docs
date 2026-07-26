# Versionshinweise zu MRBS 1.12.2

MRBS 1.12.2 erschien am 26. Mai 2026. Dieses Handbuch beschreibt diese Version.

## Sicherheit

Die Version enthält:

- Verhinderung offener Weiterleitungen;
- Korrekturen möglicher offener Weiterleitungen in mehreren Pfaden;
- eine Korrektur im Kioskmodus, geführt als CVE-2026-46688; sowie
- eine Korrektur serverseitiger Request-Fälschung beim Import,
  geführt als CVE-2026-46382.

## Kompatibilität und Wartung

Wichtige Änderungen:

- Korrekturen für PHP 8.5;
- bessere Erkennung fehlender PDO-Treiber;
- Empfehlungen für `intl` und `mbstring`;
- PHPMailer-Aktualisierungen;
- verbesserte Sprach- und Locale-Behandlung; sowie
- aktualisierte Zeitzonen-URL-Daten.

## Funktionale Verbesserungen

Neu oder verbessert:

- iCalendar-Komponenten;
- Import und Export eigener Felder;
- Vorgabewerte eigener Felder bei neuen Einträgen;
- Sortierung von Benutzern ohne Beachtung der Groß-/Kleinschreibung;
- Anwendung von Buchungsregeln auf Administratoren; sowie
- Kioskverhalten in Multisite-Installationen.

Der vollständige Verlauf steht in `NEWS` aus MRBS 1.12.2.

!!! note

    Versionshinweise ersetzen weder den
    [Upgrade-Ablauf](../operations/upgrading.md) noch die Prüfung lokaler
    Konfiguration.
