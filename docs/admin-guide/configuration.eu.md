# Konfigurazioa

MRBSk aplikazioaren balio lehenetsiak kargatzen ditu, eta, ondoren, instalazioaren ezarpen bereziekin gainidazten ditu.

## Konfigurazio fitxategiak

| Fitxategia | Helburua | Zuzenean editatu? |
| --- | --- | --- |
| `config.inc.php` | Gunearen ezarpen zehatzak eta sekretuak | Bai |
| `config.inc.php-sample` | Konfigurazio berri baterako abiapuntua | Kopiatu |
| `systemdefaults.inc.php` | Dokumentatutako aplikazio lehenetsiak | Ez |
| `areadefaults.inc.php` | Sortu berri diren eremuetarako lehenetsiak | Ez |

Ezarpen bat aldatzeko, kopiatu dagokion esleipena fitxategi lehenetsitik `config.inc.php` fitxategira, eta aldatu kopiatutako balioa.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger "Ez erakutsi konfigurazioa"

    `config.inc.php` fitxategiak datu-basearen kredentzialak eta, agian, posta- edo identitate-hornitzailearenak ditu. Mugatu fitxategirako sarbidea, eta ez erantsi inoiz produkzioko konfigurazioa bertsio-kontrolera.

## Gutxieneko konfigurazioa

Instalazio berri batek normalean eskatzen du:

```php
$timezone = "Europe/Berlin";

$url_base = "https://example.org/mrbs";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Gorde `$db_login` eta `$db_password` web-erroaren kanpoko fitxategi batean. Kargatu fitxategia [`config.inc.php`](../getting-started/installation.md) fitxategitik bide absolutua erabiliz.

[Pasahitza berrezarri](../authentication/database.md) · `db` / `$url_base`

## Sistema eta eremu lehenetsiak

Sistemaren lehenetsiak orokorrean aplikatzen dira gainidazten ez badira. Eremu lehenetsiek eremuko erregistro berriak hasieratzen dituzte.

Dauden eremuetarako, erabili administrazio interfazea. Hau nahasmen-iturri ohikoa da: eremu lehenetsi bat aldatzeak ez ditu lehendik dauden datu-baseko erregistroak berridazten.

## Antolatu tokiko gainidazketak

Mantendu erlazionatutako gainidazketak elkarrekin:

```php
/******************
 * Authentication
 ******************/
$auth["type"] = "db";
$auth["session"] = "php";

/********
 * Email
 ********/
$mail_settings['admin_backend'] = 'smtp';
$smtp_settings['host'] = 'mail.example.org';
```

Gehitu agerikoak ez diren ezarpenetarako arrazoi labur bat. Saihestu lehenetsitako fitxategi osoa kopiatzea, etorkizuneko bertsio berritzea zailagoa delako.

## Aplikatu aldaketak segurtasunez

1. Egin babeskopia `config.inc.php`.
2. Aldatu erlazionatutako ezarpen talde bat.
3. Egiaztatu PHP sintaxia:

   ```console
   php -l config.inc.php
   ```

4. Probatu administratzaile, erabiltzaile arrunt eta saioa amaitutako bisitari gisa.
5. Mantendu kredentzialak erregistro, pantaila-argazki eta arazo-txostenetatik kanpo.

Erabili [konfigurazio erreferentzia](../reference/configuration.md) ezarpen-talde egokia aurkitzeko. Konfigurazio eta mantentze lan-fluxu osoa lortzeko, ikusi [`config.inc.php` sakonean](config-file.md).
