# Usein kysytyt kysymykset

Tämä UKK tiivistää toistuvia kysymyksiä avoimista ja suljetuista tukiongelmista MRBS. Vastaukset on tarkistettu MRBS 1.12.2; vanhaa kiertotapaa ei sisällytetä vain siksi, että se esiintyi kerran ongelmassa.

## Kuinka tämä UKK valittiin

Arvostelu kattoi ongelmat, joissa oli vähintään yksi seuraavista tunnisteista: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, ja `custom view help`.

Pelkästään 26. heinäkuuta 2026 tunniste `support request` sisälsi 3 076 ongelmaa: 1 590 avointa ja 1 486 suljettua. Monet ovat tuotuja historiallisia tapauksia, kertaluonteisia mukautuksia, ominaisuuspyyntöjä tai kysymyksiä, joihin ei ole vahvistettu vastausta. Alla on vain toistuvat kysymykset, joiden vastaus on edelleen hyödyllinen versiolle 1.12.2. Ongelmalinkit tarjoavat alkuperän, eivät korvaa nykyistä kokoonpanoviittausta.

## Asennus ja diagnoosi

### Miksi näen tyhjän sivun tai HTTP 500?

Lue ensin verkkopalvelin ja PHP -virhelokit. Tyhjä sivu on vain näkyvä oire; hyödyllinen virhe on yleensä lokissa. Tarkista sitten:

1. tuettu versio PHP ja vaaditut laajennukset;
2. `config.inc.php` ja `php -l config.inc.php`;
3. tietokantayhteys ja vastaava PDO-ohjain;
4. tiedostojen käyttöoikeudet ja aktiiviset PHP-kokoonpanot; ja
5. saavuttaako epäonnistunut pyyntö aiotun asennuksen MRBS.

Älä ota käyttöön julkista virheilmoitusta PHP tuotantojärjestelmässä äläkä liitä tunnistetietoja ongelmaan. Katso [Vianetsintä](../operations/troubleshooting.md). Alkuperäisessä numerossa [tukitapaus #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) ei ollut vahvistettua tuotekohtaista korjausta, minkä vuoksi tämä vastaus alkaa paikallisten lokien todisteilla.

### Miksi tietokantaan kirjautuminen epäonnistuu cPanelissa tai jaetussa hosting-palvelussa?

Käytä tarkkaa isännöinnin ohjauspaneelin luomaa tietokantaa ja käyttäjätunnusta. cPanel lisää usein molempien etuliitteen hosting-tilin nimellä. Varmista myös, että käyttäjällä on oikeudet kyseiseen tietokantaan. `SQLSTATE[28000]` tai "Käyttäjälle estetty pääsy" on tietokannan todennus- tai myöntämisvirhe, ei taulukkovirhe MRBS.

Pidä `$db_database`, `$db_login` ja `$db_password` yhdenmukainen ohjauspaneelin arvojen kanssa. Luo skeema vasta, kun yhteys on onnistunut. Katso [numero 3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) ja [Asennus](../getting-started/installation.md).

### Miksi asetusmuutoksella ei ole vaikutusta?

Tarkista, että olet muokannut tämän käyttöönoton ja sivuston lataamaa tiedostoa `config.inc.php`. Myöhemmin määritetyt arvot ohittavat aiemmat. Olemassa oleville alueille tallennetut asetukset ovat tietokannassa; `areadefaults.inc.php` muuttaminen muuttaa oletusasetuksia vain uusille alueille. Vahvista valittu sivusto ja sen määritykset monipaikkatilassa. Lopuksi tyhjennä tai käynnistä uudelleen PHP opkoodin välimuisti tarvittaessa.

Katso [config.inc.php perusteellisesti](../admin-guide/config-file.md) ja [Vianetsintä](../operations/troubleshooting.md).

## Kirjaudu sisään ja LDAP

### Kuinka voin vaatia käyttäjiä kirjautumaan sisään ennen kuin he näkevät kalenterin?

Aseta:

```php
$auth['deny_public_access'] = true;
```

Testaa uloskirjautuneena olevaa näkymää yksityisessä selainikkunassa. Tämä asetus estää julkisen kalenterin käytön; se ei valitse tai määritä todennuksen taustaohjelmaa. Katso [numero 3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) ja [Käyttäjät ja käyttöoikeudet](../admin-guide/users-and-permissions.md).

### Miksi MRBS sanoo, että laajennus PHP LDAP puuttuu?

Asenna tai ota käyttöön laajennus LDAP verkkopalvelimen käyttämälle suoritusajalle PHP, käynnistä sitten se suoritusaika uudelleen. Komentorivi PHP ja verkkopalvelin PHP voivat ladata erilaisia `php.ini` tiedostoja, joten tarkista web-ajoaika sen sijaan, että luotat vain numeroon `php -m`. Tarkka paketin nimi ja uudelleenkäynnistyskomento riippuvat käyttöjärjestelmästä ja PHP asennuksesta.

Katso [numero 1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) ja [LDAP todennus](../authentication/ldap.md).

### Kuinka löydän oikean LDAP-perus-DN- ja käyttäjän DN-numeron?

Älä päättele hakemistopuuta organisaation nimestä. Tee kysely LDAP-asiakkaalla, kuten `ldapsearch`, käyttämällä samaa palvelinta, TLS-tilaa, perus-DN:ää, hakuidentiteettiä ja käyttäjänimiattribuuttia, joita MRBS käyttää. Active Directory käyttää yleisesti numeroa `sAMAccountName`; OpenLDAP käyttää yleisesti numeroa `uid`, mutta hakemistoskeema on määräävä.

Testaa hakuidentiteettiä erillään loppukäyttäjän sitomisesta äläkä koskaan julkaise sidossalasanoja. Väärä DN oli perimmäinen syy kohteessa [numero 1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083).

### Miten numeron LDAP käyttöoikeus voidaan rajoittaa ryhmään?

Käytä numeroa `$ldap_filter` päättääksesi, mitkä hakemiston käyttäjät voivat käyttää numeroa MRBS. Active Directory -asettelussa, jossa jäsenyys on tallennettu käyttäjäobjektiin, suodatin voi vastata arvoa `memberof`. Jos OpenLDAP-tyylinen asettelu, jossa jäsenyys on tallennettu ryhmäobjekteihin, määritä `$ldap_filter_base_dn`, `$ldap_filter_user_attr` ja sopiva `$ldap_filter`.

Käytä täsmällisiä DN- ja määritteiden nimiä hakemistosta, testaa sallittua ja hylättyä tiliä ja vahvista sisäkkäisten ryhmien toiminta. Nämä käyttöoikeussuodattimet ovat erillisiä tunnuksesta `$ldap_admin_group_dn`, joka tunnistaa järjestelmänvalvojat MRBS. Katso [numero 2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) ja [LDAP todennus](../authentication/ldap.md).

### LDAP kirjautuminen toimii; miksi käyttäjä ei ole MRBS-järjestelmänvalvoja?

Kun `$ldap_admin_group_dn` on asetettu, MRBS käyttää kyseistä ryhmää ryhmän `$auth['admin']` sijaan. Vahvista:

- koko ryhmä DN;
- `$ldap_group_member_attrib` — `memberof` oletuksena;
- että hakuidentiteetti LDAP voi lukea käyttäjän jäsenyysmääritteet; ja
- palauttaako hakemisto suoran vai sisäkkäisen jäsenyyden.

Ota LDAP-diagnostiikka väliaikaisesti käyttöön vain suojatussa testiympäristössä ja poista ne myöhemmin. Kohdassa [numero 3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943) hakuidentiteetti ei voinut aluksi lukea vaadittuja ryhmätietoja.

### Miksi LDAP voi epäonnistua MRBS päivityksen jälkeen, vaikka salasanan sidonta toimii?

Nykyinen MRBS saattaa joutua etsimään käyttäjän DN:ää ja määritteitä, kuten näyttönimeä tai sähköpostiosoitetta. Jos anonyymi haku ei ole käytettävissä, määritä:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Anna hakuidentiteetille vain sen tarvitsemat lukuoikeudet. Säilytä sen salasana asiakirjan juuren ulkopuolella ja sisällytä se suojatusta asetustiedostosta. Katso [numero 3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### Voiko MRBS etsiä useammasta kuin yhdestä LDAP hakemistosta?

Kyllä. Monet LDAP-asetukset, mukaan lukien `$ldap_host`, `$ldap_port`, `$ldap_base_dn` ja hakuattribuutit, voivat olla taulukoita. Jos yksi taulukkoa tukeva LDAP-parametri on taulukko, jokaisessa taulukkoa tukevassa parametrissa on oltava sama määrä elementtejä, yksi hakemistoa kohden.

Testaa jokaisen hakemiston kirjautumista, määritteiden hakua, pääsysuodattimia ja järjestelmänvalvojan kartoituksia. Katso [numero 3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) ja osio LDAP kohdassa `systemdefaults.inc.php`.

## Varaukset, huoneet ja luvat

### Miksi mukautettu varauskenttä toimii yhdellä varauksella, mutta epäonnistuu sarjassa?

Jokaisen mukautetun varaussarakkeen on oltava sekä `entry`- että `repeat`-taulukossa ja sama nimi, tyyppi, pituus, mitätöittävyys ja oletusarvo. Käsittele molempia sarakkeita yhtenä skeeman muutoksena.

Katso [numero 3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) ja [Mukautetut kentät](../admin-guide/custom-fields.md).

### Estääkö huoneen kapasiteetti liian monen osallistujan varauksen?

Ei. Huoneen `capacity` arvo on huoneen metatiedot, jonka näyttää MRBS; sitä ei verrata automaattisesti varauksen osallistujamäärään. Jos sivuston on pakotettava tämä sääntö, lisää identtinen osallistujamäärän mukautettu kenttä numeroihin `entry` ja `repeat` ja ota sitten käyttöön ja ylläpidä palvelinpuolen vahvistusta. Asiakaspuolen validointi ei yksin riitä.

Jos rekisteröinti on käytössä, sen tapahtumakapasiteetti ohjaa rekisteröintiä kyseiseen tapahtumaan. se ei valitse automaattisesti sopivan kokoista huonetta. Katso [numero 1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Alueet ja huoneet](../admin-guide/areas-and-rooms.md) ja [Mukautetut kentät](../admin-guide/custom-fields.md).

### Voiko yksi alue käyttää 30 minuutin jaksoja aamulla ja 15 minuutin jaksoja myöhemmin?

Ei vakioalueen konfiguroinnin kautta. Alueella on yksi aikaresoluutio. Käytä pienintä vaadittua resoluutiota koko päiväksi tai luo erilliset alueet, kun resurssit ja toimintamalli sen sallivat. Aikariippuvainen resoluutio vaatii ylläpidettyä koodin mukauttamista.

Katso [numero 4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Miksi varauksen tekijä ei näe Muokkaa tai Poista?

Tarkista nykyisen alueen varauskäytännöt numerosta **Huoneet**. Ennakko-/tulevaisuuden muokkausrajoitukset ja aiempien varausten säännöt voivat poistaa nämä toimet jopa sisällöntuottajalta. Vahvista myös kirjautuneen henkilöllisyys, omistajuus, järjestelmänvalvojan tila ja se, onko kohde yksi esiintymä vai sarja.

Numeron `areadefaults.inc.php` muuttaminen ei päivitä olemassa olevaa aluetta. Katso [numero 3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) ja [Varauskäytännöt](../admin-guide/booking-policies.md).

### Onko monihuonevarauksessa valitut huoneet pysyvästi linkitetty?

Nro MRBS luo erilliset varausmerkinnät. Jos yhtä myöhemmin muokataan tai poistetaan, muut eivät ole pysyvä linkitetty ryhmä. Älä kopioi luotua luetteloa kaikista valituista huoneista jokaiseen kuvaukseen, ellei sivusto myös ylläpidä luetteloa luonti-, muokkaus- ja poistotoimintojen aikana.

Katso [numero 2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Voinko lisätä käyttöoikeustasoja tai antaa mukautetulle roolille vain raportin käyttöoikeuden?

Vakio MRBS käyttää käyttöoikeustasoja 0, 1 ja 2. Numeeriset lisäroolit ja sivukohtaiset käyttöoikeudet edellyttävät paikallisen valtuutuksen mukauttamista, testejä ja tarkistusta jokaisen päivityksen jälkeen. Vanhan ongelman korjaustiedosto ei ole tuettu määritysvaihtoehto.

Suosittele tavallista alue/huoneen delegointia ja julkisia raportteja kapealla sallittulistalla, jos ne täyttävät vaatimuksen. Katso [numero 3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) ja [Käyttäjät ja käyttöoikeudet](../admin-guide/users-and-permissions.md).

## Sähköposti, kieli ja aika

### Miksi sähköpostin virheenkorjaus ilmoittaa "Ei vastaanottajia"?

Ota käyttöön vähintään yksi aiottu vastaanottajan rooli:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Aseta ensimmäiselle vaihtoehdolle `$mail_settings['recipients']`. Alueiden ja huoneiden ylläpitäjät säilyttävät sähköpostiosoitteensa numerossa MRBS. LDAP käyttäjät tarvitsevat luettavan ja oikein yhdistetyn sähköpostiattribuutin, kun varaaja saa ilmoituksen. Testaa sitten tapahtumien luomista, muokkaamista ja poistamista erikseen.

Katso [numero 3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) ja [Sähköposti-ilmoitukset](../admin-guide/email.md).

### Mitä arvoa minun pitäisi käyttää arvolle `$override_locale`?

Käytä BCP 47 -kielitunnistetta, kuten `en`, `en-GB`, `de`, `fr` tai `es`, älä käyttöjärjestelmän maa-asetusmerkkijonoa. Palvelimella on edelleen oltava sopivat aluetiedot. Unixin kaltaisissa järjestelmissä `locale -a` näyttää asennetut alueet.

Jätä `$override_locale` tyhjäksi, jos haluat käyttää MRBS automaattista valintaa. Katso [numero 3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) ja [Teksti ja käännökset](../admin-guide/text-and-translations.md).

### Miksi näytössä näkyvät kellonajat ovat tasan tunnin väärin?

Tarkista, järjestyksessä:

1. huoneen ja alueen aikavyöhyke;
2. maailmanlaajuinen `$timezone`;
3. PHP:n aikavyöhyke ja aikavyöhyke-datapaketti;
4. kyseisen päivämäärän kesäaikasiirtymä; ja
5. onko tallennettu aikaleima vai vain sen näyttö väärä.

Käytä aikavyöhykettä IANA, kuten `Europe/Berlin`, älä kiinteää UTC-poikkeamaa. Vanhoissa ongelmissa mainitaan versiokohtaiset muotoilun kiertotavat; `$force_strftime` ei ole asetus MRBS 1.12.2:ssa, eikä sitä saa kopioida tiedostosta [numero 3967](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967). Katso [Vianetsintä](../operations/troubleshooting.md).

### Kuinka voin mukauttaa tai kääntää ohjesivun ja käyttöliittymän tekstin?

Sovelluksen sisäinen ohjesivu on ladattu numerosta `web/site_faq/`. Esimerkiksi espanja käyttää numeroa `site_faq_es.html`; aseta `$faqfilelang = 'es'`, kun kieli on valittava erikseen. Säilytä täydellinen käännetty tiedosto jokaiselle tuetulle kielelle.

Käytä lyhyitä käyttöliittymämuutoksia varten `$vocab_override[LANG][TOKEN]` kohdassa `config.inc.php` sen sijaan, että muokkaat `web/lang/lang.*`. Mukautetut tietokantakentät käyttävät tunnuksia, kuten `entry.catering`.

Katso [numero 2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) ja [Teksti ja käännökset](../admin-guide/text-and-translations.md).

## Raportit, useat sivustot ja mukauttaminen

### Miten ajoitettu työ voi viedä raportin tai iCalendar-tiedot?

Todentamattomat GET-raportit on oletuksena poistettu käytöstä. Jos tiedot saatetaan paljastaa tällä tavalla, ota ne käyttöön tarkoituksellisesti ja rajoita niitä seuraavilla tavoilla:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Käytä arvaamatonta avainta, kapeaa alueen/huoneen sallittujen luetteloa HTTPS ja suojattua ajastinta. Testaa tarkka tulos, kun olet kirjautunut ulos. Raportin URL-osoite on käytännössä valtuustieto, ja se voi vuotaa lokien tai historian läpi.

Katso [numero 3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) ja [Haku ja raportit](../user-guide/search-and-reports.md).

### Voivatko useat MRBS-sivustot jakaa yhden taulukon?

Ei, jos heidän varausten ja asetusten on oltava erillisiä. Jokainen sivusto tarvitsee omat MRBS-taulukot joko erillisessä tietokannassa tai ainutlaatuisella `$db_tbl_prefix`-taulukolla jaetussa tietokannassa. Koodi voidaan jakaa, mutta taulukkosarjat eivät saa mennä päällekkäin.

Luo jokaisen sivuston taulukot MRBS-skeeman komentosarjoilla ja käytä sen etuliitettä johdonmukaisesti. Katso [numero 3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) ja [Monisivusto](../operations/multisite.md).

### Onko jokainen pyydetty näkymä tai teema käytettävissä määrityksessä?

Ei. Pyynnöt, kuten ylimääräisen huonetekstin lisääminen tiettyyn kalenteriasetteluun, muutoin itsenäisten varausten linkittäminen, käyttöoikeustasojen lisääminen tai teemaarkkitehtuurin korvaaminen voivat edellyttää koodimuutoksia. Ennen kuin asennat korjaustiedoston tukiongelmasta:

- tarkista, onko kohdassa 1.12.2 jo asetus- tai laajennuspiste;
- pidä muutos luotujen ja toimittajatiedostojen ulkopuolella;
- lisätä testejä luomista, muokkaamista, poistamista, yksityisyyttä ja käyttöoikeuksia varten; ja
- tallentaa mukautukset seuraavaa päivitystä varten.

Esimerkkejä ovat [mukautetun näkymän ongelma #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) ja [teemapyyntö #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).