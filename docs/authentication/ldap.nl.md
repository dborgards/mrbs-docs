# LDAP-authenticatie

LDAP-authenticatie verifieert MRBS gebruikers met een LDAP map zoals OpenLDAP of Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

De extensie PHP LDAP moet geïnstalleerd zijn.

## Verbindingsinstellingen

Configureer de directoryservers, de protocolversie, de transportbeveiliging, de unieke basisnaam en de zoekfilters in `config.inc.php`. Kopieer de relevante instellingen LDAP uit `systemdefaults.inc.php` voordat u deze wijzigt.

Voor LDAP-aanmelding met een wachtwoord is standaard LDAPS of StartTLS vereist. Als StartTLS mislukt, wordt de verbinding altijd geweigerd.

- LDAPS · `$ldap_host = 'ldaps://ldap.example.org';`
- StartTLS · `$ldap_host = 'ldap://ldap.example.org';` · `$ldap_tls = true;`

Installeer en verifieer de certificaatketen van de directoryserver. Schakel verificatie niet uit om een ​​certificaatprobleem te omzeilen.

## Gebruiker opzoeken

De inlognaam wordt gevonden met behulp van het geconfigureerde gebruikersattribuut en filter. Directory-indelingen verschillen, dus test met:

- een normale gebruiker;
- een beheerder;
- een gebruiker buiten de toegestane organisatie-eenheid;
- een uitgeschakeld account; en
- een gebruikersnaam die geldige niet-ASCII-tekens bevat, indien van toepassing.

[`ldap_escape()`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/web/lib/MRBS/Auth/AuthLdap.php)
· `LDAP_ESCAPE_FILTER` / `LDAP_ESCAPE_DN`

## Groepen en beheerders

MRBS kan directorykenmerken en groepslidmaatschap gebruiken om gebruikers te identificeren of te beschrijven. Zorg ervoor dat het gedrag van geneste groepen overeenkomt met uw directory en documenteer welke groepen MRBS beheer verlenen.

## Kenmerktoewijzing

Optionele toewijzingen kunnen e-mailadressen en weergavenamen ophalen:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Kenmerknamen en geretourneerde formaten variëren tussen LDAP-implementaties.

## Veilig problemen oplossen

Met de foutopsporingsopties LDAP kunnen directorygegevens zichtbaar worden gemaakt. Schakel ze alleen in voor een beperkte test, beperk de toegang tot de uitvoer en schakel ze onmiddellijk daarna uit.

Als het inloggen mislukt, controleer dan het transport en de certificaten voordat u de zoekfilters of inloggegevens wijzigt.