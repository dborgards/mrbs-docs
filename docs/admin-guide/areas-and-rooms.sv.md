# Områden och rum

Områden och rum utgör grunden i en MRBS-installation.

## Planera hierarkin

Använd ett område för resurser som delar schemaläggningsbeteende. Bra områdesgränser inkluderar:

- en byggnad eller campus;
- en tidszon;
- en avdelning med egna administratörer;
- en tidtabell eller tidsupplösning; eller
- en gemensam boknings- och integritetspolicy.

Använd rum för de individuella resurser som människor reserverar.

## Områdesinställningar

Områdesadministration kontrollerar inställningar som:

- tidszon;
- tidsbaserad eller periodbaserad schemaläggning;
- öppnings- och stängningstider;
- tidsluckors upplösning och standardvaraktighet;
- förboknings- och avbokningsfönster;
- maximal bokningslängd och användningsgränser;
- integritet;
- godkännande, påminnelser och bekräftelse;
- registrering; och
- standardbokningstyp.

Inställningar som sparats för ett befintligt område lagras i databasen.

!!! important

    `areadefaults.inc.php` tillhandahåller standardinställningar för **nya** områden. Att ändra det uppdaterar inte befintliga områden. Redigera befintliga områden genom **Rum**.

## Rumsinställningar

Ge varje rum ett unikt, igenkännbart namn. Beskrivningar kan inkludera kapacitet, utrustning, tillgänglighet eller platsinstruktioner.

Administratörs kontaktfält kan användas för meddelanden och delegerad hantering. Håll adresser aktuella, särskilt när områdes- eller rumsadministratörer får bokningsmeddelanden.

## Periodläge

Periodläget ersätter klocktider med namngivna platser, som lektioner eller skift. Definiera perioderna i konfigurationen innan du skapar eller ändrar ett område som använder dem.

Ändringar av en livetidtabell kan påverka hur befintliga bokningar visas. Planera och testa betydande periodförändringar innan de tillämpas i produktionen.

## Anpassade rumsfält

MRBS kan visa ytterligare databaskolumner på rum. Anpassade fält kräver en schemaändring och konfiguration för etiketter eller urvalsalternativ.

Säkerhetskopiera databasen först och följ reglerna för anpassade fält i originaldokumentet [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/INSTALL.md) för MRBS 1.14.0.
