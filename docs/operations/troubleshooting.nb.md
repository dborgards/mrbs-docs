# Feilsøking

Start med symptomet, og kontroller deretter det relevante laget uten å avsløre legitimasjon.

## Tom side eller serverfeil

1. Sjekk nettserveren og PHP feillogger.
2. Bekreft at PHP-versjonen oppfyller kravet.
3. Sjekk PHP syntaks:

   ```console
   php -l config.inc.php
   ```

4. Bekreft filtillatelser og PHPs inkludere bane.
5. Bekreft at nødvendige utvidelser er lastet inn.

## Databasetilkobling mislykkes

Sjekk `$dbsys`, vert, port, databasenavn, brukernavn, passord og tabellprefiks. Bekreft at den samsvarende PDO-driveren er installert og test nettverks- eller sockettilgang fra applikasjonsverten.

Ikke lim inn produksjonslegitimasjon i et problem.

## Innlogging mislykkes

Finn ut om feilen er i økthåndtering eller legitimasjonsverifisering. Sjekk deretter:

- de konfigurerte `$auth["session"]` og `$auth["type"]`;
- identitetsleverandørens tilgjengelighet og TLS;
- brukerfiltre, roller, grupper eller attributter;
- deaktiverte eller utløpte kontoer; og
- PHP-utvidelser som kreves av autentiseringsmetoden.

Hold en egen gjenopprettingsprosedyre for administratortilgang.

### [Økter med informasjonskapsler](../admin-guide/config-file.md#session-cookie)

`$auth['session_cookie']['include_ip']` virker nå. Med standardverdien `true` krever endret IP-adresse ny innlogging. Velg bare `false` hvis hyppige adresseendringer hindrer tilgang.

### [Tilbakestill passord](../authentication/database.md)

Med `db` krever tilbakestilling av passord en fullstendig offentlig URL i `$url_base` med protokoll, vert og sti. Ellers skjules lenken og forespørsler sendes tilbake til innlogging.

```php
$url_base = "https://example.org/mrbs";
```

## Importer en kalender via URL

Bruk den endelige HTTP- eller HTTPS-adressen. Vertsnavnet må bare peke på offentlige IP-adresser, og nettserveren må kunne kontakte verten direkte. MRBS følger ikke omdirigeringer.

Last ned kalendere fra intranettet eller en privat adresse og importer dem som filer.

## Tidene er feil

Bekreft rommets tidssone, områdetidssone, globale `$timezone`, PHP tidssone og sommertid. Bruk tidssonen til rommene, ikke nødvendigvis serveren eller administratoren.

## E-post kommer ikke

Kontroller aktivert hendelse og mottakertype, og sjekk deretter avsenderadresse, sendemetode, SMTP-tilkobling, autentisering, TLS og e-postserverlogger. Test oppretting, endring og sletting hver for seg.

## En konfigurasjonsendring har ingen effekt

Vanlige årsaker inkluderer:

- redigere en standardfil i stedet for `config.inc.php`;
- endre områdestandarder når det eksisterende området har databaseinnstillinger;
- redigere en annen distribusjon eller side i multisite-modus;
- PHP opcode bufring; og
- en senere konfigurasjonstilordning som overstyrer den tidligere.

## Samle nyttig diagnostikk

Registrer MRBS-versjonen, PHP-versjonen, databasetype, relevant utvidelsesliste, eksakt feil, berørt side og minimal reproduksjon. Rediger legitimasjon, øktidentifikatorer, e-postadresser og private bestillingsdata.
