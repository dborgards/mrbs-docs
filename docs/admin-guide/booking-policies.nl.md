# Boekingsbeleid

Het boekingsbeleid wordt voornamelijk per gebouw ingesteld. Gebruik het om operationele regels af te dwingen, zodat gebruikers ze niet zelf hoeven te onthouden.

## Tijdsgrenzen

Gebouwen kunnen het volgende definiëren:

- minimale en maximale opzegtermijn voor het maken van een boeking;
- minimale en maximale opzegtermijn voor het verwijderen van een boeking;
- maximale boekingsduur;
- vroegste en laatst toegestane boekingsdatum;
- toegestane weekdagen en feestdagen; en
- wanneer de boeking wordt geopend in de periodemodus.

## Gebruikslimieten

MRBS kan het aantal boekingen van een gebruiker of de totale geboekte tijd over een dag, week, maand, jaar of alle toekomstige boekingen beperken.

Er bestaan ​​grenzen op gebouw- en mondiaal bereik. Documenteer het resulterende beleid voor gebruikers, vooral als er meerdere limieten tegelijk van toepassing zijn.

## Gelijktijdige boekingen

Standaard kan een ruimte geen overlappende boekingen bevatten. Aanvullend beleid kan voorkomen dat een gebruiker gelijktijdige boekingen voor ruimtes of gebouwen heeft.

## Goedkeuring

Wanneer goedkeuring is ingeschakeld, beoordelen verantwoordelijke beheerders boekingen voordat deze worden goedgekeurd. Configureer ontvangers van meldingen en controleer of openstaande boekingen zichtbaar zijn voor de juiste mensen.

## Beheerdergedrag

Beheerders omzeilen traditioneel bepaalde beleidsregels. MRBS 1.13.3 bevat een configuratie om van beheerders te eisen dat ze zich ook aan het boekingsbeleid houden.

Gebruik dit wanneer beleid een echte operationele of veiligheidsbeperking vertegenwoordigt in plaats van een gemaksregel.

## Beleidsvrijstellingen

Specifieke boekingstypen kunnen worden vrijgesteld van geselecteerde limieten. Houd de uitzonderingen beperkt en documenteer waarom ze bestaan.

Het formulier controleert de maximale duur opnieuw als het reserveringstype verandert. Stel uitzonderingen voor tijden en perioden apart in.

```php
$exempt_types['max_duration_secs'] = ['A'];
$exempt_types['max_duration_periods'] = ['B'];
```

## Test de grensgevallen

Test voor elke belangrijke regel:

- precies op de toegestane grens;
- net buiten de grens;
- een terugkerende serie;
- een meerdaagse boeking;
- een normale gebruiker;
- een beheerder; En
- een boeking is verplaatst tussen gebouwen.
