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
- aikavälin resoluutio ja oletuskesto;
- ennakkovaraus- ja peruutusikkunat;
- varauksen enimmäiskesto ja käyttörajat;
- yksityisyys;
- hyväksyntä, muistutukset ja vahvistukset;
- rekisteröinti; ja
- oletusvaraustyyppi.

Olemassa olevalle alueelle tallennetut asetukset tallennetaan tietokantaan.

!!! important

    `areadefaults.inc.php` toimittaa oletusasetukset **uudelle** alueelle. Sen muuttaminen ei päivitä olemassa olevia alueita. Muokkaa olemassa olevia alueita kohdassa **Rooms**.

## Huoneen asetukset

Anna jokaiselle huoneelle ainutlaatuinen, tunnistettava nimi. Kuvaukset voivat sisältää kapasiteettia, laitteita, saavutettavuutta tai sijaintia koskevia ohjeita.

Järjestelmänvalvojan yhteystietokenttiä voidaan käyttää ilmoituksiin ja delegoituun hallintaan. Pidä osoitteet ajan tasalla, varsinkin kun alueen tai huoneen ylläpitäjät saavat varausviestejä.

## Jaksotila

Jaksotila korvaa kellonajat nimetyillä aikaväleillä, kuten oppitunnit tai työvuorot. Määritä ajat määrityksessä ennen niitä käyttävän alueen luomista tai muuttamista.

Reaaliaikaisen aikataulun muutokset voivat vaikuttaa siihen, miten olemassa olevat varaukset näytetään. Suunnittele ja testaa merkittäviä ajanjakson muutoksia ennen niiden käyttöönottoa tuotannossa.

## Mukautetut huonekentät

MRBS voi näyttää lisätietokantararakkeita huoneissa. Mukautetut kentät edellyttävät skeeman muutosta ja määrityksiä tarroille tai valintavaihtoehdoille.

Varmuuskopioi tietokanta ensin ja noudata mukautetun kentän sääntöjä alkuperäisessä `INSTALL` asiakirjassa MRBS 1.12.2.