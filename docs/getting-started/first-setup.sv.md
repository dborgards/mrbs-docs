# Första installationen

Slutför följande steg innan du ger vanliga användare åtkomst till MRBS.

## Skapa den första administratören

Standardverifieringsmetoden är `db`. På en ny installation ber MRBS dig att skapa det första administratörskontot.

Använd ett unikt konto med ett starkt lösenord. Skapa separata icke-administratörskonton för normala bokningar istället för att använda administratörskontot för det dagliga arbetet.

Om du valde en annan autentiseringsmetod ska du ange administratörsmappningen innan du fortsätter. Se [Autentisering](../authentication/index.md).

## Skapa ett område

Ett **område** grupperar rum som delar en plats, tidtabell eller bokningspolicy. Exempel inkluderar en byggnad, kontor, campus eller samling av utrustning.

1. Logga in som administratör.
2. Öppna **Rum**.
3. Lägg till ett område.
4. Ställ in dess tidszon, öppettider, tidsupplösning och bokningspolicy.
5. Spara området.

Områdesinställningar som lagras i databasen gäller för det området. Ändringar av `areadefaults.inc.php` eller motsvarande åsidosättanden påverkar bara områden som skapas senare.

## Skapa ett rum

Varje bokningsbar resurs representeras som ett rum.

1. Öppna området från **Rum**.
2. Lägg till ett rum.
3. Ge det ett tydligt namn och beskrivning.
4. Lägg till kontaktuppgifter eller en administratörsadress om det behövs.
5. Spara rummet.

Rum kan representera mer än fysiska mötesrum – till exempel fordon, utrustning, skrivbord eller undervisningslokaler.

## Gör en provbokning

Öppna en kalendervy, välj en ledig tidslucka och skapa en kort testbokning. Verifiera att:

- bokningen visas i det förväntade rummet och tidszonen;
- en annan överlappande bokning avvisas;
- skaparen kan redigera eller ta bort bokningen;
- en administratör kan hantera det; och
- konfigurerade e-postmottagare får ett meddelande.

Ta bort testbokningen när verifieringen är klar.

## Granska installationen

Som administratör, öppna **Help** och bekräfta:

- MRBS rapporterar version 1.12.2;
- det förväntade databassystemet är anslutet;
- de avsedda autentiserings- och sessionsmetoderna är aktiva;
- servertiden och rummets tidszon är korrekta; och
- nödvändiga PHP-tillägg är inlästa.

Granska sedan:

- [Säkerhet](../operations/security.md)
- [Användare och behörigheter](../admin-guide/users-and-permissions.md)
- [Bokningspolicy](../admin-guide/booking-policies.md)
- [E-postmeddelanden](../admin-guide/email.md)
