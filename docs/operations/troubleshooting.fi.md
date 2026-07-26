# Vianetsintä

Aloita oireesta ja tarkista sitten asianmukainen taso paljastamatta valtuustietoja.

## Tyhjä sivu tai palvelinvirhe

1. Tarkista verkkopalvelin ja PHP-virhelokit.
2. Varmista, että versio PHP täyttää vaatimuksen.
3. Tarkista PHP syntaksi:

   ```console
   php -l config.inc.php
   ```

4. Tarkista tiedostojen käyttöoikeudet ja PHP-polku.
5. Vahvista, että tarvittavat laajennukset on ladattu.

## Tietokantayhteys epäonnistuu

Tarkista `$dbsys`, isäntä, portti, tietokannan nimi, käyttäjätunnus, salasana ja taulukon etuliite. Varmista, että vastaava PDO-ohjain on asennettu ja testaa verkko- tai pistorasian pääsyä sovelluksen isännästä.

Älä liitä tuotantotunnuksia ongelmaan.

## Kirjautuminen epäonnistuu

Selvitä, onko vika istunnon käsittelyssä vai valtuustietojen tarkistuksessa. Tarkista sitten:

- määritetyt `$auth["session"]` ja `$auth["type"]`;
- identiteetintarjoajan saatavuus ja TLS;
- käyttäjäsuodattimet, roolit, ryhmät tai attribuutit;
- käytöstä poistetut tai vanhentuneet tilit; ja
- PHP taustajärjestelmän vaatimat laajennukset.

Pidä erillinen palautusmenettely järjestelmänvalvojan pääsyä varten.

## Ajat ovat väärässä

Tarkista huoneen aikavyöhyke, alueen aikavyöhyke, globaali `$timezone`, PHP aikavyöhyke ja kesäaikasiirtymä. Käytä huoneiden aikavyöhykettä, ei välttämättä palvelinta tai järjestelmänvalvojaa.

## Sähköposti ei tule perille

Tarkista käytössä oleva tapahtuma- ja vastaanottajan rooli ja tarkista sitten lähettäjän osoite, taustajärjestelmä, SMTP siirto, todennus, TLS ja postipalvelimen lokit. Testaa luomista, muokkaamista ja poistamista erikseen.

## Konfiguraatiomuutoksella ei ole vaikutusta

Yleisiä syitä ovat:

- oletustiedoston muokkaaminen `config.inc.php` sijaan;
- alueen oletusarvojen muuttaminen, kun olemassa olevalla alueella on tietokantaasetuksia;
- eri käyttöönoton tai sivuston muokkaaminen usean sivuston tilassa;
- PHP käyttökoodin välimuisti; ja
- myöhempi konfigurointi, joka ohittaa aikaisemman.

## Kerää hyödyllisiä diagnostiikkatietoja

Tallenna versio MRBS, versio PHP, tietokantatyyppi, relevanttien laajennusten luettelo, tarkka virhe, sivu, johon vaikuttaa, ja minimaalinen toisto. Poista kirjautumistiedot, istuntotunnisteet, sähköpostiosoitteet ja yksityiset varaustiedot.