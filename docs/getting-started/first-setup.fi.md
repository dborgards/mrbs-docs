# Ensimmäinen asennus

Suorita nämä vaiheet ennen kuin avaat numeron MRBS tavallisille käyttäjille.

## Luo ensimmäinen järjestelmänvalvoja

Oletustodennusmenetelmä on `db`. Uudessa asennuksessa MRBS pyytää sinua luomaan ensimmäisen järjestelmänvalvojan tilin.

Käytä ainutlaatuista tiliä vahvalla salasanalla. Luo erilliset muut kuin järjestelmänvalvojan tilit normaaleille varauksille sen sijaan, että käytät ylläpitäjän tiliä päivittäiseen työhön.

Jos valitsit toisen todennuksen taustaohjelman, määritä sen järjestelmänvalvojan yhdistäminen ennen kuin jatkat. Katso [Todennus](../authentication/index.md).

## Luo alue

**alue** ryhmittelee huoneita, joilla on yhteinen sijainti, aikataulu tai varauskäytäntö. Esimerkkejä ovat rakennus, toimisto, kampus tai laitekokoelma.

1. Kirjaudu sisään järjestelmänvalvojana.
2. Avaa **Huoneet**.
3. Lisää alue.
4. Aseta sen aikavyöhyke, aukioloajat, aikaresoluutio ja varauskäytäntö.
5. Tallenna alue.

Tietokantaan tallennetut alueasetukset koskevat kyseistä aluetta. Muutokset numeroon `areadefaults.inc.php` tai vastaavat ohitukset vaikuttavat vain myöhemmin luotuihin alueisiin.

## Luo huone

Jokainen varattavissa oleva resurssi esitetään huoneena.

1. Avaa alue kohdasta **Huoneet**.
2. Lisää huone.
3. Anna sille selkeä nimi ja kuvaus.
4. Lisää tarvittaessa yhteystiedot tai ylläpitäjän osoite.
5. Tallenna huone.

Huoneet voivat edustaa muutakin kuin fyysisiä kokoustiloja – esimerkiksi ajoneuvoja, laitteita, työpöytää tai opetustiloja.

## Tee testivaraus

Avaa kalenterinäkymä, valitse vapaa aika ja luo lyhyt testivaraus. Varmista, että:

- varaus näkyy odotetussa huoneessa ja aikavyöhykkeellä;
- toinen päällekkäinen varaus hylätään;
- tekijä voi muokata tai poistaa varausta;
- järjestelmänvalvoja voi hallita sitä; ja
- määritetyt sähköpostin vastaanottajat saavat viestin.

Poista testivaraus, kun vahvistus on valmis.

## Tarkista asennus

Avaa järjestelmänvalvojana **Ohje** ja vahvista:

- MRBS raportoi version 1.12.2;
- odotettu tietokantajärjestelmä on kytketty;
- aiotut todennus- ja istuntomenetelmät ovat aktiivisia;
- palvelimen aika ja huoneen aikavyöhyke ovat oikein; ja
- vaaditut PHP laajennukset on ladattu.

Tarkista sitten:

- [Turvallisuus](../operations/security.md)
- [Käyttäjät ja käyttöoikeudet](../admin-guide/users-and-permissions.md)
- [Varauskäytännöt](../admin-guide/booking-policies.md)
- [Sähköposti-ilmoitukset](../admin-guide/email.md)