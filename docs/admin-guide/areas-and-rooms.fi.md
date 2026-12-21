# Alueet ja huoneet

Alueet ja huoneet ovat MRBS-asennuksen ydin.

## Suunnittele hierarkia

Käytä aluetta resursseille, jotka jakavat aikataulukäyttäytymisen. Hyviä aluerajoja ovat mm.

- rakennus tai kampus;
- aikavyöhyke;
- osasto, jolla on omat ylläpitäjät;
- aikataulu tai aikaresoluutio; tai
- yhteinen varaus- ja tietosuojakäytäntö.

Käytä huoneita henkilökohtaisille resursseille, joita ihmiset varaavat.

## Alueasetukset

Aluehallinto ohjaa asetuksia, kuten:

- aikavyöhyke;
- aika- tai jaksoperusteinen aikataulutus;
- aukiolo- ja sulkemisajat;
- aikajakson pituus ja varauksen oletuskesto;
- ennakkovaraus- ja peruutusikkunat;
- varauksen enimmäiskesto ja käyttörajat;
- yksityisyys;
- hyväksyntä, muistutukset ja vahvistukset;
- rekisteröinti; ja
- oletusvaraustyyppi.

Olemassa olevalle alueelle tallennetut asetukset tallennetaan tietokantaan.

!!! important

    `areadefaults.inc.php` toimittaa oletusasetukset **uudelle** alueelle. Sen muuttaminen ei päivitä olemassa olevia alueita. Muokkaa olemassa olevia alueita kohdassa **Huoneet**.

## Huoneasetukset

Anna jokaiselle huoneelle ainutlaatuinen, tunnistettava nimi. Kuvaukset voivat sisältää kapasiteettia, laitteita, saavutettavuutta tai sijaintia koskevia ohjeita.

Järjestelmänvalvojan yhteystietokenttiä voidaan käyttää ilmoituksiin ja delegoituun hallintaan. Pidä osoitteet ajan tasalla, varsinkin kun alueen tai huoneen ylläpitäjät saavat varausviestejä.

## Jaksotila

Jaksotila korvaa kellonajat nimetyillä jaksoilla, kuten oppitunneilla tai työvuoroilla. Määritä jaksot asetuksissa ennen niitä käyttävän alueen luomista tai muuttamista.

Jaksotilan aikataulun muutokset voivat vaikuttaa olemassa olevien varausten näyttämiseen. Suunnittele ja testaa merkittävät jaksomuutokset ennen niiden käyttöönottoa tuotannossa.

## Mukautetut huonekentät

MRBS voi näyttää huoneiden tietokantataulun lisäsarakkeita. Mukautetut kentät edellyttävät tietokantaskeeman muutosta sekä kentän nimen tai valintavaihtoehtojen määrittämistä.

Varmuuskopioi tietokanta ensin ja noudata MRBS 1.14.0:n alkuperäisen [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/INSTALL.md)-asiakirjan mukautettuja kenttiä koskevia ohjeita.
