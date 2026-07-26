# Fejlfinding

Start med symptomet, og bekræft derefter det relevante lag uden at afsløre legitimationsoplysninger.

## Tom side eller serverfejl

1. Tjek webserveren og PHP fejllogfiler.
2. Bekræft, at PHP-versionen opfylder kravet.
3. Tjek PHP syntaks:

   ```console
   php -l config.inc.php
   ```

4. Bekræft filtilladelser og PHP's inkludere stien.
5. Bekræft, at de nødvendige udvidelser er indlæst.

## Databaseforbindelse mislykkes

Tjek `$dbsys`, vært, port, databasenavn, brugernavn, adgangskode og tabelpræfiks. Bekræft, at den matchende PDO-driver er installeret, og test netværks- eller socketadgang fra applikationsværten.

Indsæt ikke produktionslegitimationsoplysninger i et problem.

## Login mislykkes

Bestem, om fejlen er i sessionshåndtering eller legitimationsbekræftelse. Så tjek:

- de konfigurerede `$auth["session"]` og `$auth["type"]`;
- identitetsudbyderens tilgængelighed og TLS;
- brugerfiltre, roller, grupper eller attributter;
- deaktiverede eller udløbne konti; og
- PHP udvidelser påkrævet af backend.

Hold en separat gendannelsesprocedure for administratoradgang.

## Tiderne er forkerte

Bekræft rummets tidszone, områdetidszone, globale `$timezone`, PHP tidszone og sommertid. Brug tidszonen for værelserne, ikke nødvendigvis serveren eller administratoren.

## E-mail ankommer ikke

Bekræft den aktiverede begivenhed og modtagerrolle, og tjek derefter afsenderadresse, backend, SMTP transport, godkendelse, TLS og mail-serverlogfiler. Test oprette, ændre og slette separat.

## En konfigurationsændring har ingen effekt

Almindelige årsager omfatter:

- redigering af en standardfil i stedet for `config.inc.php`;
- ændring af områdestandarder, når det eksisterende område har databaseindstillinger;
- redigering af en anden implementering eller et andet websted i multisite-tilstand;
- PHP opcode caching; og
- en senere konfigurationstildeling, der tilsidesætter den tidligere.

## Saml nyttig diagnostik

Registrer MRBS-versionen, PHP-versionen, databasetype, relevant udvidelsesliste, nøjagtig fejl, berørt side og minimal reproduktion. Rediger legitimationsoplysninger, sessionsidentifikatorer, e-mailadresser og private bookingdata.