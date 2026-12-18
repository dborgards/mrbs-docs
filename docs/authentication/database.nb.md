# Databaseautentisering

Standardmetoden `db` lagrer brukere, passordhasher, profilfelt og tilgangsnivåer i MRBS-databasen.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Opprinnelig administrator

På en tom installasjon ber MRBS om den første administratorkontoen. Etterpå administrerer administratorer brukere gjennom nettgrensesnittet.

## Brukeradministrasjon

Databaseautentisering støtter:

- brukeroppretting og sletting;
- administratortilgangsnivåer;
- passordendringer og tilbakestillinger;
- profilfelt som visningsnavn og e-post; og
- beskyttelse av valgte felt fra brukerredigeringer.

Standard beskyttede felt er:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

Aktiver dette for å kreve unike e-postadresser. Se etter duplikater først.

```php
$auth['db']['unique_email'] = true;
```

## Tilbakestill passord

Med `db` krever tilbakestilling av passord en fullstendig offentlig URL i `$url_base` med protokoll, vert og sti. Ellers skjules lenken og forespørsler sendes tilbake til innlogging.

```php
$url_base = "https://example.org/mrbs";
```

Tilbakestilling av passord avhenger av en gyldig bruker-e-postadresse og riktig konfigurert utgående e-post. Tilbakestillingsnøkkelen har en begrenset levetid:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Test hele tilbakestillingsflyten før du stoler på den for kontogjenoppretting.

## Brukersletting

MRBS kan forhindre sletting av brukere referert av bestillinger:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Dette kan bevare attribusjon og rapporteringsintegritet. Bestem om oppbevarings- og personvernreglene dine favoriserer bevaring av kontooppføringen eller fjerning av personopplysninger.

## Driftsveiledning

- Gi hver person en individuell konto.
- Ikke del administratorlegitimasjon.
- Beskytt postlevering som brukes for tilbakestilling av passord.
- Gjennomgå administratorkontoer regelmessig.
- Sikkerhetskopier databasen fordi den inneholder hele identitetslageret.
