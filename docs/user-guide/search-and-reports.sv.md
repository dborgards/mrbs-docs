# Sök och rapporter

Sökfunktionen hjälper användare att hitta bokningar. Rapporter ger strukturerade resultat för ett valt datumintervall och kan exporteras.

## Sök

Använd sökning när du känner till en del av en bokningstitel, beskrivning, skapare eller annat indexerat fält. Resultaten är paginerade; standardsidans storlek styrs av `$search["count"]`.

Privata fält och bokningsdetaljer förblir föremål för åtkomstkontroll.

## Rapporter

Rapporter kan filtreras efter:

- datumintervall;
- område eller rum;
- bokningstyp;
- skapare;
- beskrivning eller andra bokningsfält; och
- anpassade fält som lagts till i databasen.

Standardrapportperioden är 60 dagar i MRBS 1.14.2.

## Exportera

Beroende på rapporten och installationskonfigurationen kan resultaten laddas ned som CSV, kalkylblad eller andra format som stöds.

Kalenderposter kan också exporteras som iCalendar-data. Detta är avsett för utbyte med kalenderklienter och andra schemaläggningssystem.

CSV-exporten lägger till en apostrof före text som börjar med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tal ändras inte.

```text
@team  →  '@team
-12    →  -12
```

## Offentliga rapporter

Administratörer kan exponera utvalda rapporter utan normal autentisering med hjälp av rapportnycklar och godkännandelistor. Detta är inaktiverat som standard.

!!! warning

    Offentlig rapportåtkomst kan avslöja bokningsinformation. Begränsa tillåtna områden och rum, använd otänkbara nycklar och verifiera resultatet när du är utloggad innan du publicerar en länk.
