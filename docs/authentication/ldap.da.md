# LDAP godkendelse

LDAP-godkendelse verificerer MRBS-brugere mod en LDAP-mappe såsom OpenLDAP eller Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Udvidelsen PHP LDAP skal installeres.

## Forbindelsesindstillinger

Konfigurer biblioteksservere, protokolversion, transportsikkerhed, fornavn og søgefiltre i `config.inc.php`. Kopier de relevante LDAP-indstillinger fra `systemdefaults.inc.php`, før du ændrer dem.

Foretrækker krypteret transport:

- LDAPS hvor understøttet; eller
- LDAP med StartTLS.

Installer og bekræft katalogserverens certifikatkæde. Deaktiver ikke verifikation for at omgå et certifikatproblem.

## Brugeropslag

Loginnavnet findes ved hjælp af den konfigurerede brugerattribut og filter. Directory layouts er forskellige, så test med:

- en normal bruger;
- en administrator;
- en bruger uden for den tilladte organisationsenhed;
- en deaktiveret konto; og
- et brugernavn, der indeholder gyldige ikke-ASCII-tegn, hvis det er relevant.

## Grupper og administratorer

MRBS kan bruge biblioteksattributter og gruppemedlemskab til at identificere eller beskrive brugere. Sørg for, at indlejrede gruppers adfærd matcher dit bibliotek og dokument, hvilke grupper der giver MRBS administration.

## Attributkortlægning

Valgfri tilknytninger kan hente e-mail-adresser og visningsnavne:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Attributnavne og returnerede formater varierer mellem LDAP implementeringer.

## Sikker fejlfinding

LDAP fejlretningsmuligheder kan afsløre katalogdetaljer. Aktiver dem kun for en begrænset test, begræns adgangen til outputtet, og deaktiver dem umiddelbart derefter.

Når login mislykkes, skal du kontrollere transport og certifikater, før du ændrer søgefiltre eller legitimationsoplysninger.