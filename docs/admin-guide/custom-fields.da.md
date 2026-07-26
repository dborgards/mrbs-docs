# Brugerdefinerede felter

MRBS 1.12.2 kan opdage yderligere databasekolonner og bruge dem som felter til reservationer, værelser og brugere. Brugerdefinerede felter er derfor skemaudvidelser, ikke indstillinger, der opretter kolonner automatisk.

!!! warning "Sikkerhedskopi først"

    Sikkerhedskopier databasen og test ændringen på en ikke-produktionsforekomst. MRBS opgraderinger opretter, migrerer eller fjerner ikke webstedsspecifikke kolonner.

## Hvor tilpassede felter understøttes

| Databasetabel | Formål | Vigtig regel |
| --- | --- | --- |
| `entry` | Ekstra data til en individuel reservation | Tilføj den identiske kolonne til `repeat` |
| `repeat` | Skabelondata til en tilbagevendende booking | Hold navn, type, længde, nullbarhed og standard identisk med `entry` |
| `room` | Ekstra rum eller ressourceegenskaber | Vises og redigeres med rumdata |
| `users` | Ekstra brugerprofildata | Bruges kun med databasegodkendelse |

En `entry` kolonne uden en identisk `repeat` kolonne får tilbagevendende reservationsoperationer til at mislykkes. Behandl parret som én skemaændring.

Brug kun bogstaver, tal og understregninger i et kolonnenavn. For kompatibilitet med PostgreSQL skal du starte den med et bogstav eller understregning. Foretrækker stabile små bogstaver som f.eks. `participant_count` eller `catering`.

## Understøttede databasetyper

| SQL type | MRBS kontrol |
| --- | --- |
| `TEXT` | Tekst med flere linjer |
| `VARCHAR` | Tekstinput eller tekst med flere linjer, afhængigt af dens maksimale længde |
| `DATE` | Indtastning af dato |
| `DECIMAL` / `NUMERIC` | Indtastning af tal |
| `INT` | Heltals input |
| `SMALLINT` / `TINYINT` | Afkrydsningsfelt, fortolket som en boolsk værdi |

Brug `SMALLINT` til booleske brugerdefinerede felter på PostgreSQL og `TINYINT` på MySQL. Andre kolonnetyper understøttes ikke af den automatiske brugerdefinerede felthåndtering.

## Tilføj et felt til skemaet

Eksemplerne antager standardtabelpræfikset `mrbs_`. Erstat den, hvis `$db_tbl_prefix` har en anden værdi.

### Booking felt

Dette eksempel tilføjer et valgfrit cateringvalg:

```sql
ALTER TABLE mrbs_entry
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;

ALTER TABLE mrbs_repeat
  ADD COLUMN catering VARCHAR(32) DEFAULT NULL;
```

Begge udsagn fungerer med MySQL og PostgreSQL. Bekræft de resulterende definitioner i begge tabeller, før du åbner reservationsformularen.

### Afkrydsningsfeltet Rum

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

I MRBS 1.12.2 bruges databasens standard, når en ny række oprettes. Vælg standardindstillinger bevidst, især for obligatoriske felter og afkrydsningsfelter.

## Giv feltet en oversat etiket

Uden en tilsidesættelse afleder MRBS etiketten fra kolonnenavnet. Definer én etiket pr. aktivt sprog i `config.inc.php`:

```php
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['de']['entry.catering'] = 'Verpflegung';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['es']['entry.catering'] = 'Catering';
```

For et `entry`/`repeat`-par skal du kun definere `entry.catering`; ingen `repeat.catering` token er nødvendig. Rum- og brugerfelter bruger tokens såsom `room.coffee_machine` og `users.phone`.

Se [Tekst og oversættelser](text-and-translations.md) for ordforrådstilsidesættelser, sprogfiler og oversatte hjælpesider.

## Vælg inputadfærd

### Faste valg

`$select_options` erstatter gratis input med en udvalgt liste:

```php
$select_options['entry.catering'] = array(
    ''  => 'Please select',
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch',
);
```

For et associativt array gemmer MRBS nøglen (`c`) og viser, søger og rapporterer værdien (`Coffee`). Dette gør det muligt at ændre ordlyden uden at omskrive lagrede data.

Undgå nøgler, der kun består af cifre: PHP konverterer heltallignende strengnøgler til heltal, så MRBS kan fortolke arrayet som indekseret. Medtag et tomt valg, når et obligatorisk valg skal starte fravalgt.

`$select_options` er understøttet for `entry.name`, `entry.description`, brugerdefinerede `entry` felter og brugerdefinerede `users` felter. De konfigurerede valgmulighedstekster er strenge for hele webstedet; selve feltetiketten kan oversættes med `$vocab_override`.

### Forslag med gratis input

Brug `$datalist_options` til forslag, mens du stadig accepterer en anden værdi:

```php
$datalist_options['entry.catering'] = array(
    'Coffee',
    'Sandwiches',
    'Hot lunch',
);
```

Det understøtter de samme felter som `$select_options`. Med associative datalister kan den lagrede nøgle være overraskende for brugerne, så test adfærden før brug.

## Obligatoriske, private og validerede felter

Gør et felt obligatorisk overalt:

```php
$is_mandatory_field['entry.catering'] = true;
```

Eller kun i områder med database-id'er 1 og 3:

```php
$is_mandatory_field['entry.catering'] = array(1, 3);
```

Områdespecifikke obligatoriske regler gælder kun for `entry` felter. Et obligatorisk afkrydsningsfelt skal være markeret før indsendelse.

Private brugerdefinerede felter understøttes for `entry` og `users`:

```php
$is_private_field['entry.internal_notes'] = true;
$is_private_field['users.phone'] = true;
```

Dette beskytter kun værdien, når private reservationer er aktiveret og konfigureret. Test enhver relevant rolle; Brug ikke brugergrænsefladebeskyttelse som erstatning for at minimere følsomme data.

Mønstervalidering er i øjeblikket begrænset til brugerdefinerede `users` tekstfelter:

```php
$pattern['users.zip_code'] = '^[0-9]{5}(?:-[0-9]{4})?$';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a ZIP code such as 12345 or 12345-6789';
```

Indtastningstekstfelter kan have oversatte pladsholdere:

```php
$vocab_override['en']['entry.catering.placeholder'] =
    'State allergies or special requirements';
```

Mønstre på klientsiden forbedrer feedback, men gør ikke et felt til et sikkert sted for hemmeligheder eller upålidelige markeringer.

## Kontrolfeltrækkefølge

Placer reservationsfelter eksplicit på oprette og se sider:

```php
$edit_entry_field_order = array(
    'name',
    'catering',
    'description',
);
```

Felter, der ikke er angivet, tilføjes i deres normale rækkefølge. Tilpassede felter kan også placeres i rapportsøgningsformularen:

```php
$report_search_field_order = array(
    'report_start',
    'report_end',
    'catering',
    'roommatch',
);
```

## Komplet eksempel

Efter tilføjelse af `catering` til begge bookingborde:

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

Indstillingsteksterne i dette eksempel forbliver de samme på alle brugergrænsefladesprog. Hvis oversatte billedtekster er et krav, skal du designe og teste en stedspecifik udvidelse i stedet for at antage, at `$select_options` oversætter dem automatisk.

## Skift, fjern og opgrader

Før du forkorter en kolonne eller ændrer dens type, skal du inspicere eksisterende værdier og teste konverteringen. Før du fjerner et felt, skal du fjerne dets konfigurationsreferencer, implementere den ændring, bekræfte, at applikationen virker, og først derefter slippe kolonnen gennem den normale databaseændringsproces. For reservationsfelter skal du ændre både `entry` og `repeat`.

Optag hver brugerdefineret kolonne i webstedets driftsdokumentation, og tjek den igen efter hver MRBS-opgradering. Standard MRBS skemascripts ejer ikke disse kolonner.

## Verifikationstjekliste

- `entry` og `repeat` definitioner er identiske for hvert reservationsfelt.
- Oprettelse, redigering, visning, kopiering og sletning af en reservation fungerer.
- En tilbagevendende serie og en forekomst kan redigeres korrekt.
- Databasestandarder anvendes på nye poster.
- Påkrævet, privat, udvalgt, dataliste og valideringsadfærd fungerer efter rolle og område.
- Etiketter vises på alle konfigurerede sprog.
- Søgning, rapporter, e-mail, kalendereksport og import/eksport viser sikre værdier.
- Rum- og brugeradministration viser kun de tilsigtede felter.
- Sikkerhedskopiering og gendannelsesprocedurer inkluderer det udvidede skema.