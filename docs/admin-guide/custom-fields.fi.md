# Mukautetut kentät

MRBS 1.12.2 voi löytää lisää tietokannan sarakkeita ja käyttää niitä kenttinä varauksille, huoneille ja käyttäjille. Muokatut kentät ovat siksi skeeman laajennuksia, eivät asetuksia, jotka luovat sarakkeita automaattisesti.

!!! warning "Varmuuskopioi ensin"

    Varmuuskopioi tietokanta ja testaa muutosta ei-tuotannossa. MRBS päivitykset eivät luo, siirrä tai poista sivustokohtaisia ​​sarakkeita.

## Missä mukautettuja kenttiä tuetaan

| Tietokantataulukko | Tarkoitus | Tärkeä sääntö |
| --- | --- | --- |
| `entry` | Lisätiedot yksittäistä varausta varten | Lisää identtinen sarake numeroon `repeat` |
| `repeat` | Toistuvan varauksen mallitiedot | Pidä nimi, tyyppi, pituus, mitätöittävyys ja oletus identtisinä `entry` kanssa |
| `room` | Ylimääräiset huone- tai resurssiominaisuudet | Näytetään ja muokataan huonetietojen kanssa |
| `users` | Ylimääräiset käyttäjäprofiilitiedot | Käytetään vain tietokannan todennuksen kanssa |

Sarake `entry` ilman identtistä saraketta `repeat` aiheuttaa toistuvien varaustoimintojen epäonnistumisen. Käsittele paria yhtenä skeeman muutoksena.

Käytä sarakkeen nimessä vain kirjaimia, numeroita ja alaviivoja. Jos haluat yhteensopivuuden numeron PostgreSQL kanssa, aloita se kirjaimella tai alaviivalla. Valitse pysyviä pieniä kirjaimia käyttäviä nimiä, kuten `participant_count` tai `catering`.

## Tuetut tietokantatyypit

| SQL-tyyppi | MRBS ohjaus |
| --- | --- |
| `TEXT` | Monirivinen teksti |
| `VARCHAR` | Tekstinsyöttö tai monirivinen teksti sen enimmäispituudesta riippuen |
| `DATE` | Päivämäärän syöttö |
| `DECIMAL` / `NUMERIC` | Numeron syöttö |
| `INT` | Kokonaisluvun syöttö |
| `SMALLINT` / `TINYINT` | Valintaruutu, tulkitaan Boolen arvoksi |

Käytä `SMALLINT` mukautettuja Boolen kenttiä varten PostgreSQL ja `TINYINT` kohdassa MySQL. Automaattinen mukautetun kentän käsittely ei tue muita saraketyyppejä.

## Lisää kenttä skeemaan

Esimerkeissä oletuksena on taulukon oletusetuliite `mrbs_`. Vaihda se, jos `$db_tbl_prefix` on muu arvo.

### Varauskenttä

Tämä esimerkki lisää valinnaisen ateriavaihtoehdon:

```sql
ALTER TABLE mrbs_entry
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;

ALTER TABLE mrbs_repeat
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;
```

Molemmat lauseet toimivat MySQL ja PostgreSQL kanssa. Tarkista tuloksena olevat määritelmät molemmista taulukoista ennen varauslomakkeen avaamista.

### Huoneen valintaruutu

=== "MySQL"

    ```sql
    ALTER TABLE mrbs_room
      ADD COLUMN coffee_machine TINYINT NOT NULL DEFAULT 0;
    ```

=== "PostgreSQL"

    ```sql
    ALTER TABLE mrbs_room
      ADD COLUMN coffee_machine SMALLINT NOT NULL DEFAULT 0;
    ```

MRBS 1.12.2:ssa tietokannan oletusarvoa käytetään, kun uusi rivi luodaan. Valitse oletusarvot tarkoituksella, erityisesti pakollisille kentille ja valintaruuduille.

## Anna kentälle käännetty otsikko

Ilman ohitusta MRBS johtaa tunnisteen sarakkeen nimestä. Määritä yksi tunniste kutakin aktiivista kieltä kohden `config.inc.php`:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';
```

Parille `entry`/`repeat` määritä vain `entry.catering`; `repeat.catering` -tunnusta ei tarvita. Huone- ja käyttäjäkentät käyttävät tunnuksia, kuten `room.coffee_machine` ja `users.phone`.

Katso kohdasta [Teksti ja käännökset](text-and-translations.md) sanaston ohituksia, kielitiedostoja ja käännettyjä ohjesivuja.

## Valitse syöttötapa

### Kiinteät valinnat

`$select_options` korvaa ilmaisen syötteen valintaluettelolla:

```php
$select_options['entry.catering'] = array(
    ''  => 'Please select',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);
```

Assosiatiivisessa taulukossa MRBS tallentaa avaimen (`c`) ja näyttää, hakee ja raportoi arvon (`Coffee`). Tämä mahdollistaa sanamuodon muuttamisen ilman tallennettujen tietojen uudelleenkirjoittamista.

Vältä avaimia, jotka koostuvat vain numeroista: PHP muuntaa kokonaislukumaiset merkkijonoavaimet kokonaisluvuiksi, joten MRBS saattaa tulkita taulukon indeksoiduksi. Sisällytä tyhjä valinta, kun pakollinen valinta on aloitettava valitsemattomana.

`$select_options` on tuettu `entry.name`-, `entry.description`-, mukautetuille `entry`- ja mukautetuille kentille `users`. Määritetyt vaihtoehtojen otsikot ovat koko sivuston laajuisia merkkijonoja; itse kenttätunniste voidaan kääntää koodilla `$vocab_override`.

### Ehdotuksia vapaalla syötteellä

Käytä `$datalist_options` ehdotuksiin, mutta hyväksy toinen arvo:

```php
$datalist_options['entry.catering'] = array(
    'Coffee',
    'Sandwiches',
    'Hot lunch',
);
```

Se tukee samoja kenttiä kuin `$select_options`. Assosiatiivisten tietolistojen avulla tallennettu avain voi yllättää käyttäjiä, joten testaa käyttäytymistä ennen käyttöä.

## Pakolliset, yksityiset ja vahvistetut kentät

Tee kentästä pakollinen kaikkialla:

```php
$is_mandatory_field['entry.catering'] = true;
```

Tai vain alueilla, joilla on tietokantatunnukset 1 ja 3:

```php
$is_mandatory_field['entry.catering'] = array(1, 3);
```

Aluekohtaiset pakolliset säännöt koskevat vain `entry`-kenttiä. Pakollinen valintaruutu on valittava ennen lähettämistä.

Yksityisiä mukautettuja kenttiä tuetaan `entry` ja `users`:

```php
$is_private_field['entry.internal_notes'] = true;
$is_private_field['users.phone'] = true;
```

Tämä suojaa arvoa vain, kun yksityiset varaukset ovat käytössä ja määritettyjä. Testaa jokainen asiaankuuluva rooli; Älä käytä käyttöliittymän yksityisyyttä arkaluonteisten tietojen minimoimisen korvikkeena.

Mallin vahvistus on tällä hetkellä rajoitettu mukautettuihin `users` tekstikenttiin:

```php
$pattern['users.zip_code'] = '^[0-9]{5}(?:-[0-9]{4})?$';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a ZIP code such as 12345 or 12345-6789';
```

Syöttötekstikentissä voi olla käännettyjä paikkamerkkejä:

```php
$vocab_override['en']['entry.catering.placeholder'] =
    'State allergies or special requirements';
```

Asiakaspuolen mallit parantavat palautetta, mutta eivät muuta kenttää turvalliseksi paikaksi salaisuuksille tai epäluotettaville merkinnöille.

## Hallitse kenttäjärjestystä

Sijoita varauskentät nimenomaisesti luonti- ja katselusivuille:

```php
$edit_entry_field_order = array(
    'name',
    'catering',
    'description',
);
```

Kentät, joita ei ole listattu, liitetään normaalissa järjestyksessä. Mukautetut kentät voidaan sijoittaa myös raportin hakulomakkeeseen:

```php
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
    'roommatch',
);
```

## Täydellinen esimerkki

Kun olet lisännyt numeron `catering` molempiin varauspöytiin:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';

$select_options['entry.catering'] = array(
    ''  => '—',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);

$is_mandatory_field['entry.catering'] = array(1, 3);
$edit_entry_field_order = array('name', 'catering', 'description');
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
);
```

Tämän esimerkin asetustekstit pysyvät samoina kaikilla käyttöliittymän kielillä. Jos käännetyt vaihtoehdon kuvatekstit ovat pakollisia, suunnittele ja testaa sivustokohtainen laajennus sen sijaan, että oletat `$select_options` kääntävän ne automaattisesti.

## Muuta, poista ja päivitä

Ennen kuin lyhennät saraketta tai muutat sen tyyppiä, tarkista olemassa olevat arvot ja testaa muunnos. Ennen kuin poistat kentän, poista sen määritysviitteet, ota muutos käyttöön, varmista, että sovellus toimii ja pudota sarake vasta sitten tavallisen tietokannan muutosprosessin kautta. Muuta varauskentissä sekä `entry` että `repeat`.

Tallenna jokainen mukautettu sarake sivuston käyttödokumentaatioon ja tarkista se uudelleen jokaisen MRBS päivityksen jälkeen. Vakiomallin MRBS-skeemakomentosarjat eivät omista näitä sarakkeita.

## Vahvistuksen tarkistuslista

- `entry` ja `repeat` määritelmät ovat samat jokaisessa varauskentässä.
- Varauksen luominen, muokkaaminen, katseleminen, kopioiminen ja poistaminen toimii.
- Toistuva sarja ja yksi esiintymä voidaan muokata oikein.
- Tietokannan oletusasetuksia sovelletaan uusiin tietueisiin.
- Vaadittu, yksityinen, valinta, tietoluettelo ja validointi toimivat roolin ja alueen mukaan.
- Tarrat näkyvät kaikilla määritetyillä kielillä.
- Haku, raportit, sähköposti, kalenterin vienti ja tuonti/vienti näyttävät turvalliset arvot.
- Huone- ja käyttäjähallinta näyttää vain aiotut kentät.
- Varmuuskopiointi- ja palautusmenettelyt sisältävät laajennetun skeeman.