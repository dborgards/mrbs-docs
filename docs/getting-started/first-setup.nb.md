# Første oppsett

Fullfør disse trinnene før du åpner MRBS for vanlige brukere.

## Opprett den første administratoren

Standard autentiseringsmetode er `db`. På en ny installasjon ber MRBS deg om å opprette den første administratorkontoen.

Bruk en unik konto med et sterkt passord. Opprett separate ikke-administratorkontoer for vanlige bestillinger i stedet for å bruke administratorkontoen til daglig arbeid.

Hvis du valgte en annen autentiseringsbackend, må du definere administratortilordningen før du fortsetter. Se [Autentisering](../authentication/index.md).

## Lag et område

Et **område** grupperer rom som deler en plassering, tidsplan eller bestillingspolicy. Eksempler inkluderer en bygning, kontor, campus eller samling av utstyr.

1. Logg på som administrator.
2. Åpne **Rooms**.
3. Legg til et område.
4. Angi tidssone, åpningstider, tidsoppløsning og bestillingspolicy.
5. Lagre området.

Områdeinnstillinger som er lagret i databasen, gjelder for dette området. Endringer i `areadefaults.inc.php` eller tilsvarende overstyringer påvirker bare områder opprettet senere.

## Lag et rom

Hver reserverbare ressurs er representert som et rom.

1. Åpne området fra **Rooms**.
2. Legg til et rom.
3. Gi den et tydelig navn og beskrivelse.
4. Legg til kontaktdetaljer eller en administratoradresse om nødvendig.
5. Redd rommet.

Rom kan representere mer enn fysiske møterom – for eksempel kjøretøy, utstyr, skrivebord eller undervisningsrom.

## Foreta en testbestilling

Åpne en kalendervisning, velg en tilgjengelig tidsluke og opprett en kort testbestilling. Bekreft at:

- bestillingen vises i forventet rom og tidssone;
- en annen overlappende bestilling avvises;
- skaperen kan redigere eller slette bestillingen;
- en administrator kan administrere det; og
- konfigurerte e-postmottakere mottar en melding.

Slett testbestillingen når verifiseringen er fullført.

## Se gjennom installasjonen

Som administrator, åpne **Help** og bekreft:

- MRBS rapporterer versjon 1.12.2;
- det forventede databasesystemet er tilkoblet;
- de tiltenkte autentiserings- og øktmetodene er aktive;
- servertiden og tidssonen for rommet er riktig; og
- nødvendige PHP utvidelser er lastet inn.

Gå deretter gjennom:

- [Sikkerhet](../operations/security.md)
- [Brukere og tillatelser](../admin-guide/users-and-permissions.md)
- [Bestillingsregler](../admin-guide/booking-policies.md)
- [E-postvarsler](../admin-guide/email.md)