# Arazoak konpontzea

Hasi sintomatik, gero egiaztatu dagokion geruza kredentzialak erakutsi gabe.

## Orri hutsik edo zerbitzariaren errorea

1. Egiaztatu web-zerbitzaria eta PHP erroreen erregistroak.
2. Egiaztatu PHP bertsioak baldintza betetzen duela.
3. Egiaztatu PHP sintaxia:

   ```console
   php -l config.inc.php
   ```

4. Egiaztatu fitxategien baimenak eta PHP-ren barne-bidea.
5. Berretsi beharrezko luzapenak kargatuta daudela.

## Datu-basearen konexioak huts egin du

Egiaztatu `$dbsys`, ostalaria, ataka, datu-basearen izena, erabiltzaile-izena, pasahitza eta taula-aurrizkia. Egiaztatu bat datorren PDO kontrolatzailea instalatuta dagoela eta probatu sare edo socket sarbidea aplikazioaren ostalaritik.

Ez itsatsi produkzio-kredentzialak arazo batean.

## Saio-hasieran huts egin du

Zehaztu hutsegitea saioaren kudeaketan edo kredentzialak egiaztatzean dagoen. Ondoren egiaztatu:

- konfiguratutako `$auth["session"]` eta `$auth["type"]`;
- identitate-hornitzailearen erabilgarritasuna eta TLS;
- erabiltzaileen iragazkiak, rolak, taldeak edo atributuak;
- desgaitutako edo iraungitako kontuak; eta
- PHP backend-ak behar dituen luzapenak.

Mantendu beste berreskuratze-prozedura bat administratzailea sartzeko.

## Garaiak oker daude

Egiaztatu gelako ordu-zona, eremuaren ordu-eremua, `$timezone` globala, PHP ordu-eremua eta udako trantsizioa. Erabili gelen ordu-zona, ez zertan zerbitzaria edo administratzailea.

## Posta elektronikoa ez da iristen

Egiaztatu gaituta dagoen gertaera eta hartzailearen rola, gero egiaztatu igorlearen helbidea, backend-a, SMTP garraioa, autentifikazioa, TLS eta posta-zerbitzariaren erregistroak. Probatu sortu, aldatu eta ezabatu bereizita.

## Konfigurazio-aldaketak ez du eraginik

Arrazoi arruntak honako hauek dira:

- lehenetsitako fitxategi bat editatzea `config.inc.php`-ren ordez;
- eremu lehenetsiak aldatzea lehendik dagoen eremuak datu-basearen ezarpenak dituenean;
- beste inplementazio edo gune bat editatzea gune anitzeko moduan;
- PHP opcode cachea; eta
- geroagoko konfigurazio-esleipena aurrekoa gainditzen duena.

## Diagnostiko erabilgarriak bildu

Grabatu MRBS bertsioa, PHP bertsioa, datu-base mota, dagokion luzapen-zerrenda, errore zehatza, kaltetutako orria eta gutxieneko erreprodukzioa. Erredaktatu kredentzialak, saio-identifikatzaileak, helbide elektronikoak eta erreserba-datu pribatuak.