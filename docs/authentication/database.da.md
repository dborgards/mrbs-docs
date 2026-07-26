# Databasegodkendelse

Standardmetoden `db` gemmer brugere, hashes til adgangskode, profilfelter og adgangsniveauer i MRBS-databasen.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Oprindelig administrator

På en tom installation beder MRBS om den første administratorkonto. Derefter administrerer administratorer brugere via webgrænsefladen.

## Brugeradministration

Databasegodkendelse understøtter:

- brugeroprettelse og sletning;
- administratoradgangsniveauer;
- adgangskodeændringer og nulstillinger;
- profilfelter såsom vist navn og e-mail; og
- beskyttelse af udvalgte felter mod brugerredigeringer.

De beskyttede standardfelter er:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

## Adgangskode nulstillet

Nulstilling af adgangskode afhænger af en gyldig bruger-e-mail-adresse og korrekt konfigureret udgående post. Nulstillingsnøglen har en begrænset levetid:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Test hele nulstillingsflowet, før du stoler på det til kontogendannelse.

## Brugersletning

MRBS kan forhindre sletning af brugere, der henvises til af bookinger:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Dette kan bevare tilskrivning og rapporteringsintegritet. Beslut om din opbevarings- og privatlivspolitik foretrækker at bevare kontoregistreringen eller fjerne personlige data.

## Driftsvejledning

- Giv hver person en individuel konto.
- Del ikke administratorlegitimationsoplysninger.
- Beskyt postlevering, der bruges til nulstilling af adgangskode.
- Gennemgå administratorkonti regelmæssigt.
- Sikkerhedskopier databasen, fordi den indeholder det komplette identitetslager.