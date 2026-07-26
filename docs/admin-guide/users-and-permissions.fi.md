# Käyttäjät ja käyttöoikeudet

MRBS käyttää kolmea käyttöoikeustasoa:

| Taso | Merkitys | Tyypillisiä ominaisuuksia |
| --- | --- | --- |
| 0 | Tuntematon käyttäjä | Katso yleisölle sallittuja tietoja |
| 1 | Todennettu käyttäjä | Luo varauksia ja hallinnoi omia varauksiaan |
| 2 | Järjestelmänvalvoja | Hallitse huoneita, alueita, käyttäjiä ja muiden käyttäjien varauksia |

Tarkat käyttöoikeudet riippuvat todennuksen, istunnon ja varauskäytännön asetuksista.

## Tietokannan käyttäjät

Oletustodennusmenetelmällä `db` käyttäjät ja käyttöoikeustasot tallennetaan tietokantaan MRBS ja niitä hallitaan käyttäjän hallintaliittymän kautta.

Järjestelmänvalvojat voivat luoda käyttäjiä, muuttaa käyttöoikeustasoja, nollata salasanoja ja hallita suojattuja profiilikenttiä.

## Ulkoiset käyttäjät

Tunnisteilla LDAP, SAML, WordPressillä, Joomlalla tai muulla ulkoisella palveluntarjoajalla tunnistetietoja hallitaan verkkotunnuksen MRBS ulkopuolella. MRBS tarvitsee edelleen tavan tunnistaa järjestelmänvalvojat, yleensä määritysten, ulkoisten ryhmien, roolien tai attribuuttien avulla.

Älä luo päällekkäisiä paikallisia tunnistetietoja, kun ulkoinen toimittaja on totuuden lähde.

## Alueen ja huoneiden ylläpitäjät

Alueen ja huoneiden yhteyshenkilöt voivat vastaanottaa ilmoituksia ja käytännöistä riippuen hallita resurssiensa varauksia. Käytä näitä rooleja päivittäisen työn delegoimiseen ilman järjestelmän laajuista hallintaa.

## Rajoita ominaisuuksia

MRBS 1.12.2 sisältää rajoitusasetukset:

- julkinen pääsy;
- kuka voi tehdä varauksia;
- toistuvat, usean päivän tai usean huoneen varaukset;
- muiden käyttäjien varausten kopioiminen;
- muiden käyttäjien ja rekisteröijien näkyvyys;
- rekisteröinti toisen käyttäjän puolesta;
- ylläpitäjän poikkeukset varauskäytännöistä; ja
- ylläpitäjille varatut varaustyypit.

Tarkista nämä säätimet yhdessä sen sijaan, että otat ne käyttöön erikseen.

## Vähimmän etuoikeuden periaate

- Pidä järjestelmänvalvojien määrä pienenä.
- Käytä erillistä järjestelmänvalvojaa ja tavallisia tilejä mahdollisuuksien mukaan.
- Poista käyttöoikeus välittömästi, kun vastuut muuttuvat.
- Suojaa salasanan palautus ja sähköpostiasetukset.
- Testaa julkisia ja todennettuja näkymiä erikseen.