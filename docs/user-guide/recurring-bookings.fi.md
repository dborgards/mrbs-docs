# Toistuvat varaukset

Toistuvat varaukset luovat sarjan yhdestä varauslomakkeesta. Ne ovat hyödyllisiä viikoittaisissa tiimikokouksissa, kuukausikatsauksissa, opetusjaksoissa ja muissa säännöllisissä tapahtumissa.

## Luo sarja

Kun toistuminen on saatavilla:

1. Tee varaus normaalisti.
2. Ota toistovaihtoehto käyttöön.
3. Valitse toistumiskuvio ja -väli.
4. Aseta sarjan päättymispäivä.
5. Tarkista luodut päivämäärät ja tallenna.

Tarjotut tarkat kuviot riippuvat määritetystä kalenteritilasta.

## Kuukausittaiset positiot

MRBS erottaa numeroidun arkipäivän ja kuukauden viimeisen arkipäivän.

- **Fifth Monday** luo esiintymän vain kuukausissa, joissa on viisi maanantaita.
- **Viime maanantai** käyttää neljättä maanantaita, kun kuukaudessa on vain neljä.

Sama ero pätee laskettaessa taaksepäin kuun lopusta.

## Konfliktit ja rajat

Jokainen luotu esiintymä tarkistetaan. Sarja voi epäonnistua, kun:

- yksi tai useampi päivämäärä on ristiriidassa olemassa olevan varauksen kanssa;
- tapahtuma rikkoo aluepolitiikkaa;
- sarja ylittää määritetyn merkintöjen enimmäismäärän; tai
- pyydetty lopetuspäivä on sallitun varausikkunan ulkopuolella.

MRBS 1.12.2 oletuksena on enintään 366 luotua merkintää. Järjestelmänvalvojat voivat muuttaa numeroa `$max_rep_entrys`, mutta heidän tulee pitää käytännöllinen rajoitus vahingossa tapahtuvien suurten sarjojen estämiseksi.

## Muuta tai poista sarja

Kun muokkaat tai poistat toistuvaa varausta, MRBS erottaa yksittäisen esiintymän ja sarjan.

Käytä kertaluonteista muutosta poikkeukseen, kuten siirrettyyn kokoukseen. Vaihda sarjaa, kun itse aikataulu on muuttunut.

!!! warning

    Ennen kuin poistat pitkäkestoisen sarjan tai muutat sitä olennaisesti, tarkista, onko yksittäisiä esiintymiä jo muutettu. Sarjan laajuinen toimenpide voi vaikuttaa suunniteltua enemmän varauksiin.