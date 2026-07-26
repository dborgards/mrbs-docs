# LDAP autentificare

Autentificarea LDAP verifică utilizatorii MRBS cu un director LDAP, cum ar fi OpenLDAP sau Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Trebuie instalată extensia PHP LDAP.

## Setări de conexiune

Configurați serverele de directoare, versiunea protocolului, securitatea transportului, numele distinctiv de bază și filtrele de căutare în `config.inc.php`. Copiați setările relevante LDAP din `systemdefaults.inc.php` înainte de a le modifica.

Prefer transportul criptat:

- LDAPS acolo unde este acceptat; sau
- LDAP cu StartTLS.

Instalați și verificați lanțul de certificate al serverului de director. Nu dezactivați verificarea pentru a rezolva o problemă legată de certificat.

## Căutare utilizator

Numele de autentificare este localizat folosind atributul utilizatorului configurat și filtrul. Aspectele directoarelor diferă, așa că testați cu:

- un utilizator normal;
- un administrator;
- un utilizator din afara unității organizaționale permise;
- un cont dezactivat; şi
- un nume de utilizator care conține caractere valide non-ASCII, dacă este cazul.

## Grupuri și administratori

MRBS poate folosi atributele de director și apartenența la grup pentru a identifica sau descrie utilizatori. Asigurați-vă că comportamentul grupurilor imbricate se potrivește cu directorul dvs. și documentați grupurile care acordă administrare MRBS.

## Maparea atributelor

Mapările opționale pot prelua adrese de e-mail și nume afișate:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Numele atributelor și formatele returnate variază între implementările LDAP.

## Depanare în siguranță

LDAP opțiunile de depanare pot expune detaliile directorului. Activați-le doar pentru un test limitat, restricționați accesul la ieșire și dezactivați-le imediat după aceea.

Când autentificarea eșuează, verificați transportul și certificatele înainte de a schimba filtrele de căutare sau acreditările.