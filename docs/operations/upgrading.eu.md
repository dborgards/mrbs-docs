# Berritzea

Planifikatu MRBSren bertsio-berritzea aplikazioaren eta datu-basearen aldaketa gisa.

## Berritzea baino lehen

1. Irakurri tarteko bertsio bakoitzaren bertsio-oharrak.
2. Egin datu-basearen babeskopiak eta egiaztatu leheneratu daitekeela.
3. Egin babeskopiak `config.inc.php`, gai pertsonalizatuak, guneko FAQ fitxategiak eta tokiko beste aldaketa batzuk.
4. Dokumentatu uneko PHP, datu-base, autentifikazio eta posta-konfigurazioa.
5. Ekoizpen sistemen mantentze-leiho bat programatu.

!!! warning

    Ez gainidatzi instalazioa tokiko aldaketak berez mantenduko direla pentsatuz. Konparatu konfigurazioa adibide berriarekin, eta aplikatu berriro nahita egindako gainidazketak.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 bertsioaren oharrak](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Cookie bidezko saioak](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- `$auth['session_cookie']['secret']` falta bada, hutsik badago edo lehengo balio lehenetsia badu, MRBSk ausazko sinadura-gakoa sortu eta datu-basean gordetzen du. Erabiltzaileek berriro hasi behar dute saioa.
- `$auth['session_cookie']['include_ip']` ezarpenak orain eragina du. Balio lehenetsiarekin (`true`), IP helbidea aldatzean berriro hasi behar da saioa. Aukeratu `false` soilik maiz aldatzeak sarbidea oztopatzen badu.

## 1.14.0 → 1.14.1 {#calendar-url}

**Egutegia URL bidez inportatzea**

Erabili behin betiko HTTP edo HTTPS URLa. Ostalari-izenak IP helbide publikoetara soilik jo behar du, eta web-zerbitzariak ostalariarekin zuzenean konektatu ahal izan behar du. MRBSk ez ditu birbideratzeak jarraitzen.

Deskargatu intraneteko edo helbide pribatu bateko egutegia eta inportatu fitxategi gisa.

## 1.13.x → 1.14.0

- Kendu `checklang.php` fitxategiaren kopia zaharrak web-direktoriotik. Exekutatu [`check_language.php`](../admin-guide/text-and-translations.md) probako kopia batean. `$auth['check_language_users']` zerrendako administratzaileek soilik dute sarbidea.
- [`config`](../authentication/index.md) metodoak jada ez dakar adibideko konturik. Zehaztu zure erabiltzaileak `config.inc.php` fitxategiko `$auth['user']` aldagaian.
- Pasahitz bidezko [LDAP](../authentication/ldap.md) autentifikazioak LDAPS edo StartTLS behar du lehenespenez. StartTLS negoziazioak huts egiten badu, konexioa beti baztertzen da.
- [POP3](../authentication/external.md#pop3) bidezko USER/PASS autentifikazioak konexio zifratua behar du lehenespenez.
- Autentifikazioa erabiltzen duen [SMTP](../admin-guide/email.md) konexioak TLS behar du lehenespenez. `$smtp_settings['secure']` hutsik badago, STARTTLS erabiltzen da.

!!! warning

    Utzi salbuespen hauek desgaituta. Gaituz gero, pasahitzak sarean agerian gera daitezke.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

`db` erabiltzean, pasahitza berrezartzeko, ezarri URL publiko osoa `$url_base` aldagaian, protokoloa, ostalaria eta bidea barne. Bestela, esteka ezkutatu eta eskaerak saioa hasteko orrira bideratzen dira.

```php
$url_base = "https://example.org/mrbs";
```

- `ext` eta `nw` erabiltzean, eman zuriuneak dituzten argumentuak array batean. Kateak zuriuneetan banatzen dira, baita komatxoen barruan ere.
- CSV esportazioak apostrofoa gehitzen die `=`, `+`, `-`, `@`, `TAB`, `CR` karaktereekin hasten diren testuei. Zenbakiak ez dira aldatzen.
- Kendu `$clipped`. Hileko ikuspegiak `$clipped_month` erabiltzen jarraitzen du.

[Kanpoko programa](../authentication/external.md) · [Bilaketa eta txostenak](../user-guide/search-and-reports.md)

## Ordeztu aplikazioaren fitxategiak

Instalatu `web/` direktorioaren edukia direktorio berri batean. Zaharra gainidatziz gero, fitxategi zaharkituak gera daitezke.

Bereziki:

- hasi `config.inc.php-sample` berritik;
- transferitu beharrezko balioak `config.inc.php` zaharretik;
- berriro aplikatu gai pertsonalizatuak eta FAQ edukia nahita; eta
- ez ordezkatu lehenetsitako fitxategi berriak kopia zaharrekin.

## Datu-basearen berritzea

Eskema estandarrak 82 bertsioan jarraitzen du. Ez exekutatu berriro instalazio-scriptak.

MRBSk automatikoki eguneratzen ditu onartutako eskema zaharrak aplikazioa lehen aldiz exekutatzen denean. Datu-basearen kredentzialak eska ditzake taulak aldatzeko eskubideekin.

Erabili eguneratze-kontu dedikatu bat exekuzio-denborako kontu arruntak eskema aldatu ezin badu.

## Egiaztapena

Egiaztatu ostalaria eta bidea berrezartzeko mezuan. Erreserbatu baliabide bera ordu berean bi saiotan batera. Erreserba bakarra onartu behar da.

Berritu ondoren, probatu:

- saioa hasi eta amaitu;
- administratzaile sarbidea;
- egun, aste eta hilabete ikuspegiak;
- sortu, editatu eta ezabatu;
- erreserba errepikatuak;
- onarpena eta erregistroa gaituta dagoenean;
- bilaketa, txostenak eta esportazioa;
- posta elektronikoaren bidalketa; eta
- autentifikazio- edo integrazio-bideak, hala nola LDAP, SAML edo CMS bidezko saio-hasiera.

Administratzaile gisa, egiaztatu **Laguntza** orrian MRBSren eta eskemaren espero diren bertsioak agertzen direla.

## Itzuli

Berreskuratzeak aurreko aplikazio-fitxategiak eta datu-base bateragarrien babeskopia behar ditu. Fitxategiak soilik leheneratzen badituzu, baliteke aplikazio zaharra eskema berriago batera konektatuta uztea.
