# Maiz egiten diren galderak

Ohiko galdera honek MRBS laguntza-arazo irekietatik datozen galderak laburtzen ditu. Erantzunak MRBS 1.12.2-rekin egiaztatu dira; konponbide zahar bat ez da sartzen ale batean behin agertu zelako soilik.

## FAQ hau nola hautatu den

Berrikuspenean, gutxienez etiketa hauetako bat duten gaiak bildu ziren: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, eta `custom view help`.

2026ko uztailaren 26an, `support request` etiketak bakarrik 3.076 ale zituen: 1.590 irekita eta 1.486 itxita. Asko inportatutako kasu historikoak, pertsonalizazio puntualak, eginbideen eskaerak edo erantzun baieztatu gabeko galderak dira. 1.12.2rako oraindik erabilgarria den erantzuna duten galdera errepikariak baino ez dira jasotzen jarraian. Arazoen estekek jatorria ematen dute, ez uneko konfigurazio-erreferentziaren ordezko.

## Instalazioa eta diagnostikoa

### Zergatik ikusten dut orri zuri bat edo HTTP 500?

Irakurri lehenik web-zerbitzaria eta PHP errore-erregistroak. Orri huts bat sintoma ikusgaia baino ez da; errore erabilgarria normalean erregistro batean dago. Ondoren egiaztatu:

1. onartzen den PHP bertsioa eta beharrezko luzapenak;
2. `config.inc.php` `php -l config.inc.php`rekin;
3. datu-basearen konexioa eta bat datorren PDO kontrolatzailea;
4. fitxategi-baimenak eta PHP konfigurazio aktiboa; eta
5. huts egiten duen eskaera nahi den MRBS instalaziora iristen den.

Ez gaitu PHP erroreen bistaratzea publikoa produkzio-sistema batean eta ez itsatsi kredentzialak arazo batean. Ikusi [Arazoak konpontzea](../operations/troubleshooting.md). [laguntza kasua #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) jatorrizkoak ez zuen produktuaren konponketa zehatzik baieztatu, horregatik erantzun hau tokiko erregistroetako ebidentziarekin hasten da.

### Zergatik huts egiten du datu-basearen saioak cPanel-en edo hosting partekatuan?

Erabili ostalaritzako kontrol panelak sortutako datu-base zehatza eta erabiltzaile-izena. cPanel-ek askotan biak jartzen ditu ostalaritza-kontuaren izenarekin. Erabiltzaileak datu-base horretan pribilegioak dituela ere egiaztatu. `SQLSTATE[28000]` edo "Erabiltzailearentzat sarbidea ukatua" datu-basearen autentifikazio edo esleipen-errore bat da, ez MRBS taula-errore bat.

Mantendu `$db_database`, `$db_login` eta `$db_password` kontrol-paneleko balioekin koherentea. Sortu eskema konexioa arrakasta izan ondoren. Ikus [alea #3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) eta [Instalazioa](../getting-started/installation.md).

### Zergatik ez du eraginik konfigurazio-aldaketak?

Egiaztatu inplementazio eta gune honek kargatutako `config.inc.php` editatu duzula. Geroago esleitutako balioek aurrekoak gainidazten dituzte. Dauden eremuetarako gordetako ezarpenak datu-basean bizi dira; `areadefaults.inc.php` aldatzeak eremu berrietarako soilik lehenetsiak aldatzen ditu. Gune anitzeko moduan, berretsi hautatutako gunea eta bere konfigurazioa. Azkenik, garbitu edo berrabiarazi PHP opcode cachea dagokionean.

Ikusi [config.inc.php sakonean](../admin-guide/config-file.md) eta [Arazoak konpontzea](../operations/troubleshooting.md).

## Hasi saioa eta LDAP

### Nola eskatu dezaket erabiltzaileei saioa hastea egutegia ikusi aurretik?

Multzoa:

```php
$auth['deny_public_access'] = true;
```

Probatu saioa amaitutako ikuspegia arakatzaile pribatuko leiho batean. Ezarpen honek egutegi publikoaren sarbidea blokeatzen du; ez du autentifikazio backend-a aukeratzen edo konfiguratzen. Ikusi [alea #3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) eta [Erabiltzaileak eta baimenak](../admin-guide/users-and-permissions.md).

### Zergatik dio MRBS PHP LDAP luzapena falta dela?

Instalatu edo gaitu LDAP luzapena web zerbitzariak erabiltzen duen PHP exekuzio-denborarako, ondoren, berrabiarazi exekuzio-denbora hori. Komando-lerroak PHP eta web-zerbitzariak PHP fitxategi desberdinak karga ditzakete `php.ini`, beraz, egiaztatu web exekuzioa `php -m` bakarrik fidatu beharrean. Paketearen izen zehatza eta berrabiarazi komandoa sistema eragilearen eta PHP instalazioaren araberakoak dira.

Ikusi [1022 alea](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) eta [LDAP autentifikazioa](../authentication/ldap.md).

### Nola aurkitzen ditut LDAP oinarrizko DN eta erabiltzaile DN zuzenak?

Ez ondorioztatu direktorioen zuhaitza erakunde baten izenetik. Kontsultatu LDAP bezero batekin, hala nola `ldapsearch`, MRBS erabiliko dituen zerbitzari bera erabiliz, TLS modua, oinarrizko DN, bilaketa-identitatea eta erabiltzaile-izen atributua erabiliz. Active Directory normalean `sAMAccountName` erabiltzen du; OpenLDAP normalean `uid` erabiltzen du, baina direktorio-eskema autoritarioa da.

Probatu bilaketa-identitatea azken erabiltzailearen loturatik bereizita eta ez argitaratu inoiz lotura-pasahitza. DN oker bat izan zen [alea #1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083)-n.

### Nola muga daiteke LDAP sarbidea talde bati?

Erabili `$ldap_filter` MRBS zein direktorio erabiltzaile atzi dezaketen erabakitzeko. Kidetza erabiltzaile-objektuan gordetzen den Active Directory diseinu baterako, iragazki batek `memberof` bat etor daiteke. Kidetza taldeko objektuetan gordetzen den OpenLDAP estiloko diseinu baterako, konfiguratu `$ldap_filter_base_dn`, `$ldap_filter_user_attr` eta `$ldap_filter` egokia.

Erabili direktorioko DN eta atributuen izen zehatzak, probatu baimendutako eta baztertutako kontu bat eta berretsi habiatutako taldeek nola jokatzen duten. Sarbide-iragazki hauek `$ldap_admin_group_dn`-tik bereizten dira, MRBS administratzaileak identifikatzen dituena. Ikusi [2033 alea](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) eta [LDAP autentifikazioa](../authentication/ldap.md).

### LDAP saioa hasteko funtzionatzen du; zergatik ez da erabiltzailea MRBS administratzailea?

`$ldap_admin_group_dn` ezartzen denean, MRBS talde hori erabiltzen du `$auth['admin']`-ren ordez. Berretsi:

- talde osoa DN;
- `$ldap_group_member_attrib` — `memberof` lehenespenez;
- LDAP bilaketa-identitateak erabiltzailearen kidetasun-atributuak irakur ditzakeela; eta
- direktorioak kidetasun zuzena edo habiaratua itzultzen duen.

Gaitu aldi baterako LDAP diagnostikoak proba-ingurune babestu batean soilik eta kendu itzazu ondoren. [alea #3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943)-n, bilaketa-identitateak ezin izan zuen hasiera batean irakurri beharrezko taldearen informazioa.

### Zergatik huts egin dezake LDAP MRBS berritze baten ondoren, pasahitzak lotzeak funtzionatzen duen arren?

Uneko MRBS baliteke erabiltzailearen DN-a eta bistaratzeko izena edo helbide elektronikoa bezalako atributuak bilatu behar izatea. Bilaketa anonimoa erabilgarri ez badago, konfiguratu:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Eman bilaketa-identitateari behar dituen irakurtzeko baimenak soilik. Mantendu bere pasahitza dokumentuaren errotik kanpo eta sartu babestutako konfigurazio fitxategi batetik. Ikusi [alea #3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### MRBS LDAP direktorio bat baino gehiago bilatu al dezake?

Bai. LDAP ezarpen asko, `$ldap_host`, `$ldap_port`, `$ldap_base_dn` eta bilaketa-atributuak barne, array izan daitezke. Array-gai den LDAP parametro bat array bat bada, array-gai den parametro bakoitzak elementu kopuru bera izan behar du, bat direktorio bakoitzeko.

Probatu saio-hasiera, atributuen bilaketa, sarbide-iragazkiak eta administratzaileen mapak direktorioa bakoitzarentzat. Ikusi [alea #3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) eta LDAP atala `systemdefaults.inc.php`.

## Erreserbak, gelak eta baimenak

### Zergatik funtzionatzen du erreserba-eremu pertsonalizatuak erreserba baterako baina huts egiten du serie batean?

Erreserba pertsonalizatutako zutabe bakoitzak `entry` eta `repeat` tauletan egon behar du izen, mota, luzera, baliogabetasun eta lehenetsi berdinarekin. Tratatu bi zutabeak eskema aldaketa bat bezala.

Ikusi [alea #3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) eta [Eremu pertsonalizatuak](../admin-guide/custom-fields.md).

### Gelaren edukierak parte-hartzaile gehiegi dituen erreserba egitea eragozten al du?

Ez. Gelaren `capacity` balioa MRBS-k bistaratzen dituen gelako metadatuak dira; ez da automatikoki konparatzen erreserba baten parte-hartzaileen kopuruarekin. Gune batek arau hau bete behar badu, gehitu `entry` eta `repeat` parte-hartzaileen zenbaketa-eremu pertsonalizatu berdina, gero ezarri eta mantendu zerbitzariaren baliozkotzea. Bezeroaren aldetik baliozkotzea bakarrik ez da nahikoa.

Izen-ematea gaituta badago, bere gertaeren gaitasunak kontrolatzen du ekitaldi horretarako erregistratzea; ez du automatikoki tamaina egokiko gela bat hautatzen. Ikusi [alea #1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Eremuak eta gelak](../admin-guide/areas-and-rooms.md) eta [Eremu pertsonalizatuak](../admin-guide/custom-fields.md).

### Erabili al ditzake eremu batek 30 minutuko tarteak goizean eta 15 minutuko tarteak geroago?

Ez eremuaren konfigurazio estandarraren bidez. Eremu batek denbora bakarreko bereizmena du. Erabili behar den bereizmen txikiena egun osorako, edo sortu eremu bereiziak baliabideak eta funtzionamendu ereduak ahalbidetzen duenean. Denboraren araberako ebazpenak kodea pertsonalizatzea eskatzen du.

Ikusi [alea #4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Zergatik ezin du erreserba-sortzaile batek Editatu edo Ezabatu ikusi?

Egiaztatu lehendik dagoen eremuko erreserba-politika **Logelak** bidez. Aurretik/etorkizuneko edizio mugek eta iraganeko erreserben arauek ekintza horiek ezaba ditzakete sortzailearengandik ere. Baieztatu saioa hasitako identitatea, jabetza, administratzailearen egoera eta elementua agerraldi bat edo serie bat den ere.

`areadefaults.inc.php` aldatzeak ez du lehendik dagoen eremurik eguneratzen. Ikusi [alea #3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) eta [Erreserba politikak](../admin-guide/booking-policies.md).

### Gela anitzeko erreserba batean hautatutako gelak betirako lotuta al daude?

MRBS zenbakiak erreserba-sarrera bereiziak sortzen ditu. Geroago bat editatzen edo ezabatzen bada, besteak ez dira estekatutako talde iraunkorrak. Ez kopiatu hautatutako gela guztien zerrenda deskribapen guztietan, guneak sortu, editatu eta ezabatzeko eragiketetan zerrenda hori mantentzen ez badu behintzat.

Ikusi [alea #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Sarbide-maila gehiago gehi ditzaket edo pertsonalizatutako rol bati soilik eman al diezaiokete sarbidea berri emateko?

MRBS estandarrak 0, 1 eta 2 sarbide-mailak erabiltzen ditu. Zenbakizko rol gehigarriek eta orrialdeko baimen espezifikoek tokiko baimena pertsonalizatzea, probak eta berrikustea behar dute bertsio berritu ondoren. Arazo zahar bateko adabakia ez da konfigurazio aukera onartzen.

Hobetu eremu/gela-ordezkaritza estandarra eta baimen-zerrenda estuekin txosten publikoak, non eskakizuna betetzen duten. Ikusi [alea #3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) eta [Erabiltzaileak eta baimenak](../admin-guide/users-and-permissions.md).

## Posta elektronikoa, hizkuntza eta ordua

### Zergatik ematen du mezu elektronikoen arazketa "Hartzailerik ez"?

Gaitu nahi den hartzaile rol bat gutxienez:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Lehen aukerarako, ezarri `$mail_settings['recipients']`. Arloko eta geletako administratzaileentzat, mantendu haien helbide elektronikoak MRBS helbidean. LDAP erabiltzaileek mezu elektronikoaren atributu irakurgarria eta zuzen mapatua behar dute erreserbatzaileari jakinarazpena egiten zaionean. Ondoren, probatu sortu, editatu eta ezabatu gertaerak bereizita.

Ikusi [alea #3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) eta [Posta elektroniko bidezko jakinarazpenak](../admin-guide/email.md).

### Zein balio erabili behar dut `$override_locale`?

Erabili `en`, `en-GB`, `de`, `fr` edo `es` bezalako BCP 47 hizkuntza-etiketa, ez sistema eragilearen lokalizazio kate bat. Zerbitzariak tokiko datu egokiak izan behar ditu oraindik. Unix antzeko sistemetan, `locale -a` instalatutako lokalak erakusten ditu.

Utzi `$override_locale` hutsik MRBS hautaketa automatikoa erabiltzeko. Ikusi [alea #3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) eta [Testua eta itzulpenak](../admin-guide/text-and-translations.md).

### Zergatik bistaratzen dira ordubete zehatz-mehatz oker?

Egiaztatu, ordenan:

1. gela eta eremuaren ordu-zona;
2. `$timezone` globala;
3. PHP-ren ordu-eremua eta ordu-eremua-datuen paketea;
4. kaltetutako dataren udako trantsizioa; eta
5. gordetako denbora-zigilua edo soilik bere bistaratzea oker dagoen.

Erabili IANA ordu-zona, esate baterako, `Europe/Berlin`, ez UTC desplazamendu finko bat. Arazo zaharrek bertsioaren formatearen konponbide espezifikoak aipatzen dituzte; `$force_strftime` ez da MRBS 1.12.2-ko ezarpen bat eta ezin da [alea #3967](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967)-tik kopiatu. Ikusi [Arazoak konpontzea](../operations/troubleshooting.md).

### Nola pertsonalizatu edo itzultzen ditut Laguntza orria eta interfazearen testua?

Aplikazio barruko Laguntza orria `web/site_faq/`-tik kargatzen da. Adibidez, gaztelaniak `site_faq_es.html` erabiltzen du; ezarri `$faqfilelang = 'es'` hizkuntza esplizituki hautatu behar denean. Gorde itzulitako fitxategi osoa onartzen den hizkuntza bakoitzeko.

Interfazearen aldaketa laburrak egiteko, erabili `$vocab_override[LANG][TOKEN]` `config.inc.php`-n `web/lang/lang.*` editatu beharrean. Datu-base pertsonalizatuen eremuek `entry.catering` bezalako tokenak erabiltzen dituzte.

Ikusi [alea #2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) eta [Testua eta itzulpenak](../admin-guide/text-and-translations.md).

## Txostenak, multisite eta pertsonalizazioa

### Nola esporta ditzake programatutako lan batek txosten bat edo iCalendar datuak?

Autentifikatu gabeko GET txostenak lehenespenez desgaituta daude. Informazioa horrela agerian egon badaiteke, gaitu nahita eta mugatu hauekin:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Erabili asmaezina den giltza, eremu/gela-zerrenda estu bat, HTTPS eta babestutako programatzaile bat. Probatu irteera zehatza saioa amaituta duzun bitartean. Txostenaren URLa kredentzial bat da eta erregistroetan edo historian isur daiteke.

Ikusi [alea #3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) eta [Bilaketa eta txostenak](../user-guide/search-and-reports.md).

### MRBS gune askok taula multzo bat parteka dezakete?

Ez, ez haien erreserbak eta ezarpenak bereizi behar badira. Gune bakoitzak bere MRBS taulak behar ditu, datu-base bereizi batean edo datu-base partekatu batean `$db_tbl_prefix` bakarrarekin. Kodea parteka daiteke, baina taula multzoak ez dira gainjarri behar.

Sortu gune guztietako taulak MRBS eskema scriptekin eta aplikatu bere aurrizkia koherentziaz. Ikusi [alea #3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) eta [Multigune](../operations/multisite.md).

### Eskatutako ikuspegi edo gai bakoitza konfigurazioaren bidez eskuragarri al dago?

Ez. Egutegi-diseinu jakin batean gela-testu gehigarria txertatzea, bestela independenteak diren erreserbak lotzea, sarbide-mailak gehitzea edo gaiaren arkitektura ordezkatzea, adibidez, kode aldaketak eska ditzakete. Laguntza-arazo baten adabaki bat aplikatu aurretik:

- egiaztatu 1.12.2-k ezarpen edo luzapen punturik baduen;
- mantendu aldaketa sortutako eta saltzaileen fitxategietatik kanpo;
- gehitu probak sortzeko, editatzeko, ezabatzeko, pribatutasunerako eta baimenetarako; eta
- grabatu pertsonalizazioa hurrengo bertsio berritzeko.

Adibideak [Ikuspegi pertsonalizatua #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) eta [#22 gaiaren eskaera](https://github.com/meeting-room-booking-system/mrbs-code/issues/22) dira.