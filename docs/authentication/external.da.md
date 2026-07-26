# Eksterne identitetsudbydere

MRBS 1.12.2 kan integreres med flere eksisterende identitetssystemer. Foretrække den metode, der allerede er betjent og understøttet af din organisation.

## CAS

Konfigurer CAS-værten, porten og konteksten, og angiv en betroet CA-certifikatsti.

```php
$auth["type"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Hold servervalidering aktiveret i produktionen.

## SAML

SAML support bruger en eksisterende SimpleSAMLphp installation. Konfigurer dens absolutte sti, godkendelseskilden og attributtilknytning:

```php
$auth["type"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Tilknyt en uforanderlig, unik identitet til MRBS brugernavnet. Test attributfravær og ændringer samt den vellykkede vej.

## WordPress og Joomla

Disse metoder indlæser det omgivende CMS og genbruger dets konti og roller. Konfigurer den relative installationssti og kort eksplicit bruger- og administratorroller.

Opgraderinger til CMS kan påvirke integrationsadfærd. Test MRBS login efter hver CMS-opgradering.

## Wix

Wix-integration bruger en websteds API-nøgle og badge eller profiloplysninger. Hold API-legitimationsoplysninger ude af lageret, og brug de snævrest tilgængelige tilladelser.

## Ekstern database

`db_ext` læser brugere fra en separat SQL-database. Konfigurer en dedikeret skrivebeskyttet databasekonto, hvor det er muligt, og vælg det korrekte adgangskodeformat.

## Eksternt program

Metoden `ext` overfører godkendelsesarbejde til en konfigureret eksekverbar. Behandl programmet og hvert argument som sikkerhedsfølsomt. Undgå shell-interpolation, begræns filsystemtilladelser, og log aldrig adgangskoder.

## Udrulningstjekliste

- Bekræft identitetsudbyder TLS.
- Kortadministratorer eksplicit.
- Testlog ud og sessionsudløb.
- Test deaktiverede og fjernede brugere.
- Definer adfærd under leverandørens nedetid.
- Hold en gendannelsesprocedure for konfigurationsfejl.