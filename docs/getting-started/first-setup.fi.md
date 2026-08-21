# Alkumääritykset

Suorita nämä vaiheet ennen kuin avaat MRBS:n tavallisille käyttäjille.

## Luo ensimmäinen järjestelmänvalvoja

Oletustodennusmenetelmä on `db`. Uudessa asennuksessa MRBS kehottaa luomaan ensimmäisen järjestelmänvalvojan tilin.

Käytä ainutlaatuista tiliä vahvalla salasanalla. Luo erilliset muut kuin järjestelmänvalvojan tilit normaaleille varauksille sen sijaan, että käytät ylläpitäjän tiliä päivittäiseen työhön.

Jos valitsit muun todennusmenetelmän, määritä järjestelmänvalvojien vastaavuudet ennen jatkamista. Katso [Todennus](../authentication/index.md).

## Luo alue

**Alue** ryhmittelee huoneita, joilla on yhteinen sijainti, aikataulu tai varauskäytäntö. Esimerkkejä ovat rakennus, toimisto, kampus tai laitekokoelma.

1. Kirjaudu sisään järjestelmänvalvojana.
2. Avaa **Huoneet**.
3. Lisää alue.
4. Aseta sen aikavyöhyke, aukioloajat, aikaresoluutio ja varauskäytäntö.
5. Tallenna alue.

Tietokantaan tallennetut alueasetukset koskevat kyseistä aluetta. Tiedostoon `areadefaults.inc.php` tehdyt muutokset ja vastaavat ohitukset vaikuttavat vain myöhemmin luotuihin alueisiin.

## Luo huone

Jokainen varattavissa oleva resurssi esitetään huoneena.

1. Avaa alue kohdasta **Huoneet**.
2. Lisää huone.
3. Anna sille selkeä nimi ja kuvaus.
4. Lisää tarvittaessa yhteystiedot tai ylläpitäjän osoite.
5. Tallenna huone.

Huoneet voivat edustaa muutakin kuin fyysisiä kokoustiloja – esimerkiksi ajoneuvoja, laitteita, työpöytiä tai opetustiloja.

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

- MRBS ilmoittaa versioksi 1.12.2;
- odotettu tietokantajärjestelmä on kytketty;
- aiotut todennus- ja istuntomenetelmät ovat aktiivisia;
- palvelimen aika ja huoneen aikavyöhyke ovat oikein; ja
- vaaditut PHP-laajennukset on ladattu.

Tarkista sitten:

- [Turvallisuus](../operations/security.md)
- [Käyttäjät ja käyttöoikeudet](../admin-guide/users-and-permissions.md)
- [Varauskäytännöt](../admin-guide/booking-policies.md)
- [Sähköposti-ilmoitukset](../admin-guide/email.md)
