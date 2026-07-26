# Monisivusto

Monipaikkatila antaa yhden MRBS-koodiasennuksen palvella useita loogisesti erillisiä sivustoja.

```php
$multisite = true;
```

Jokaisella sivustolla on määrityshakemisto:

```text
sites/
└── example/
    └── config.inc.php
```

Sivustot valitaan käyttämällä kyselymerkkijonoa:

```text
https://rooms.example.org/?site=example
```

## Eristysmalli

Jokaisen sivuston tulee käyttää vähintään omaa taulukon etuliitettä:

```php
$db_tbl_prefix = 'example_';
```

Sivuston määritykset voivat myös ohittaa teeman, todennuksen, sähköpostin ja muut asetukset.

!!! warning

    Multisite on jaettu sovelluskoodi, ei vahva vuokralaisen eristys. Määritysvirhe tai sovelluksen haavoittuvuus voi vaikuttaa useampaan kuin yhteen sivustoon. Käytä erillisiä käyttöönottoja, kun tarvitaan vahvempaa eristystä.

## Toiminnalliset näkökohdat

- Varmuuskopioi jokaisen sivuston taulukot ja asetukset.
- Päivitä kaikki sivustot yhdessä, koska ne jakavat koodin.
- Testaa todennus erikseen jokaiselle sivustolle.
- Varmista, että luodut linkit säilyttävät sivustovalinnan.
- Tarkista kioskitila ja julkiset raportit kussakin sivustokontekstissa.
- Asiakirjataulukon etuliitteet välttääksesi vahingossa tapahtuvan sivustojen välisen ylläpidon.

WordPressin usean sivuston todennusta ei tueta MRBS 1.12.2 -integraatiossa.