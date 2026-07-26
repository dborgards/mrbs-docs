# Ofte stillede spørgsmål

Denne FAQ samler tilbagevendende spørgsmål fra åbne og lukkede MRBS supportproblemer. Svarene er blevet kontrolleret mod MRBS 1.12.2; en gammel løsning er ikke inkluderet, blot fordi den engang dukkede op i et nummer.

## Hvordan denne FAQ blev valgt

Gennemgangen dækkede problemer med mindst én af disse etiketter: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, og `custom view help`.

Den 26. juli 2026 indeholdt `support request`-mærket alene 3.076 numre: 1.590 åbne og 1.486 lukkede. Mange er importerede historiske sager, engangstilpasninger, funktionsanmodninger eller spørgsmål uden et bekræftet svar. Kun tilbagevendende spørgsmål med et svar, der stadig er nyttigt til 1.12.2, er inkluderet nedenfor. Problemlinks angiver oprindelse, ikke en erstatning for den aktuelle konfigurationsreference.

## Installation og diagnose

### Hvorfor ser jeg en tom side eller HTTP 500?

Læs webserveren og PHP fejllogfilerne først. En tom side er kun det synlige symptom; den nyttige fejl er normalt i en log. Så tjek:

1. den understøttede PHP version og påkrævede udvidelser;
2. `config.inc.php` med `php -l config.inc.php`;
3. databaseforbindelse og den matchende PDO-driver;
4. filtilladelser og den aktive PHP konfiguration; og
5. om den mislykkede anmodning når den tilsigtede MRBS installation.

Aktiver ikke offentlig PHP fejlvisning på et produktionssystem, og indsæt ikke legitimationsoplysninger i et problem. Se [Fejlfinding](../operations/troubleshooting.md). Den originale [supportsag #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) havde ingen bekræftet produktspecifik rettelse, hvorfor dette svar starter med bevis fra de lokale logfiler.

### Hvorfor mislykkes databaselogin på cPanel eller delt hosting?

Brug den nøjagtige database og det brugernavn, der er oprettet af værtskontrolpanelet. cPanel præfikser ofte begge med hosting-kontonavnet. Kontroller også, at brugeren har privilegier på databasen. `SQLSTATE[28000]` eller "Adgang nægtet for bruger" er en databasegodkendelses- eller tilladelsesfejl, ikke en MRBS tabelfejl.

Hold `$db_database`, `$db_login` og `$db_password` i overensstemmelse med kontrolpanelets værdier. Opret først skemaet, når forbindelsen lykkes. Se [nummer #3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) og [Installation](../getting-started/installation.md).

### Hvorfor har en konfigurationsændring ingen effekt?

Tjek, at du har redigeret `config.inc.php`, der er indlæst af denne installation og dette websted. Værdier tildelt senere tilsidesætter tidligere værdier. Indstillinger gemt for eksisterende områder live i databasen; ændring af `areadefaults.inc.php` ændrer kun standarder for nye områder. I multisite-tilstand skal du bekræfte det valgte sted og dets konfiguration. Til sidst skal du rydde eller genstarte PHP opcode-cache, hvor det er relevant.

Se [config.inc.php i dybden](../admin-guide/config-file.md) og [Fejlfinding](../operations/troubleshooting.md).

## Log ind og LDAP

### Hvordan kan jeg kræve, at brugere logger ind, før de ser kalenderen?

Sæt:

```php
$auth['deny_public_access'] = true;
```

Test den loggede ud i et privat browservindue. Denne indstilling blokerer offentlig kalenderadgang; den vælger eller konfigurerer ikke godkendelses-backend. Se [nummer #3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) og [Brugere og tilladelser](../admin-guide/users-and-permissions.md).

### Hvorfor siger MRBS, at udvidelsen PHP LDAP mangler?

Installer eller aktiver udvidelsen LDAP for den PHP runtime, der bruges af webserveren, genstart derefter køretiden. Kommandolinje PHP og webserver PHP kan indlæse forskellige `php.ini` filer, så bekræft web-runtime i stedet for kun at stole på `php -m`. Det nøjagtige pakkenavn og genstartskommando afhænger af operativsystemet og PHP installationen.

Se [nummer #1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) og [LDAP godkendelse](../authentication/ldap.md).

### Hvordan finder jeg den korrekte LDAP base-DN og bruger-DN?

Udled ikke bibliotekstræet fra et organisationsnavn. Forespørg det med en LDAP-klient såsom `ldapsearch`, ved hjælp af den samme server, TLS-tilstand, base-DN, søgeidentitet og brugernavn-attribut, som MRBS vil bruge. Active Directory bruger almindeligvis `sAMAccountName`; OpenLDAP bruger almindeligvis `uid`, men katalogskemaet er autoritativt.

Test søgeidentiteten separat fra slutbrugerbindingen, og udgiv aldrig bindingsadgangskoder. En forkert DN var grundårsagen i [nummer #1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083).

### Hvordan kan LDAP adgang begrænses til en gruppe?

Brug `$ldap_filter` til at bestemme, hvilken mappebrugere der må få adgang til MRBS. For et Active Directory-layout, hvor medlemskab er gemt på brugerobjektet, kan et filter matche `memberof`. For et layout i OpenLDAP-stil, hvor medlemskab er gemt på gruppeobjekter, skal du konfigurere `$ldap_filter_base_dn`, `$ldap_filter_user_attr` og en passende `$ldap_filter`.

Brug det nøjagtige DN og attributnavne fra biblioteket, test en tilladt og en afvist konto, og bekræft, hvordan indlejrede grupper opfører sig. Disse adgangsfiltre er adskilt fra `$ldap_admin_group_dn`, som identificerer MRBS administratorer. Se [nummer #2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) og [LDAP godkendelse](../authentication/ldap.md).

### LDAP login fungerer; hvorfor er brugeren ikke MRBS-administrator?

Når `$ldap_admin_group_dn` er indstillet, bruger MRBS denne gruppe i stedet for `$auth['admin']`. Bekræft:

- den fulde gruppe DN;
- `$ldap_group_member_attrib` — `memberof` som standard;
- at LDAP søgeidentiteten kan læse brugerens medlemsattributter; og
- om biblioteket returnerer direkte eller indlejret medlemskab.

Aktiver kun LDAP-diagnostik midlertidigt i et beskyttet testmiljø, og fjern dem bagefter. I [nummer #3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943) kunne søgeidentiteten i første omgang ikke læse de påkrævede gruppeoplysninger.

### Hvorfor kan LDAP mislykkes efter en MRBS-opgradering, selvom adgangskodebinding virker?

Nuværende MRBS skal muligvis søge efter en brugers DN og attributter såsom vist navn eller e-mail. Hvis anonym søgning ikke er tilgængelig, konfigurer:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Giv søgeidentiteten kun de læsetilladelser, den har brug for. Hold dens adgangskode uden for dokumentroden og medtag den fra en beskyttet konfigurationsfil. Se [nummer #3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### Kan MRBS søge i mere end én LDAP mappe?

Ja. Mange LDAP-indstillinger, herunder `$ldap_host`, `$ldap_port`, `$ldap_base_dn` og søgeattributter, kan være arrays. Hvis én array-kompatibel LDAP-parameter er en array, skal hver array-kompatible parameter have det samme antal elementer, en pr. mappe.

Test login, attributopslag, adgangsfiltre og administratorkortlægning for hver mappe. Se [nummer #3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) og afsnittet LDAP i `systemdefaults.inc.php`.

## Bookinger, værelser og tilladelser

### Hvorfor fungerer et brugerdefineret bookingfelt for én booking, men mislykkes for en serie?

Hver tilpasset bookingkolonne skal eksistere i både `entry` og `repeat` tabellerne med samme navn, type, længde, nullbarhed og standard. Behandl begge kolonner som én skemaændring.

Se [nummer #3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) og [Brugerdefinerede felter](../admin-guide/custom-fields.md).

### Forhindrer værelseskapacitet en booking med for mange deltagere?

Nej. Værdien `capacity` er rummetadata vist med MRBS; det sammenlignes ikke automatisk med en reservations deltagerantal. Hvis et websted skal håndhæve denne regel, skal du tilføje et identisk tilpasset antal deltagere til `entry` og `repeat` og derefter implementere og vedligeholde validering på serversiden. Kun validering på klientsiden er utilstrækkelig.

Hvis registrering er aktiveret, styrer dens begivenhedskapacitet registreringen for den begivenhed; den vælger ikke automatisk et rum af passende størrelse. Se [nummer #1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Områder og rum](../admin-guide/areas-and-rooms.md) og [Brugerdefinerede felter](../admin-guide/custom-fields.md).

### Kan et område bruge 30-minutters slots om morgenen og 15-minutters slots senere?

Ikke gennem standard områdekonfiguration. Et område har engangsopløsning. Brug den mindste nødvendige opløsning for hele dagen, eller opret separate områder, når ressourcerne og driftsmodellen tillader det. En tidsafhængig opløsning kræver en vedligeholdt kodetilpasning.

Se [nummer #4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Hvorfor kan en bookingskaber ikke se Rediger eller Slet?

Tjek det eksisterende områdes bookingpolitik gennem **Rooms**. Forudgående/fremtidige redigeringsgrænser og regler for tidligere reservationer kan fjerne disse handlinger selv fra skaberen. Bekræft også den indloggede identitet, ejerskab, administratorstatus og om elementet er en forekomst eller en serie.

Ændring af `areadefaults.inc.php` opdaterer ikke et eksisterende område. Se [nummer #3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) og [Bestillingspolitikker](../admin-guide/booking-policies.md).

### Er værelser udvalgt i en flerrumsbooking permanent forbundet?

nr. MRBS opretter separate reservationsposter. Hvis en senere redigeres eller slettes, er de andre ikke en varig sammenkædet gruppe. Kopier ikke en genereret liste over alle udvalgte rum til hver beskrivelse, medmindre webstedet også vedligeholder denne liste under oprettelse, redigering og sletning.

Se [nummer #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Kan jeg tilføje flere adgangsniveauer eller give en brugerdefineret rolle kun rapportadgang?

Standard MRBS bruger adgangsniveauer 0, 1 og 2. Yderligere numeriske roller og sidespecifikke tilladelser kræver en lokal godkendelsestilpasning, test og gennemgang efter hver opgradering. En patch fra et gammelt problem er ikke en understøttet konfigurationsmulighed.

Foretrækker standard område/rum delegation og offentlige rapporter med smalle tilladelseslister, hvor de opfylder kravet. Se [nummer #3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) og [Brugere og tilladelser](../admin-guide/users-and-permissions.md).

## E-mail, sprog og tid

### Hvorfor rapporterer e-mailfejlretning "Ingen modtagere"?

Aktiver mindst én tiltænkt modtagerrolle:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

For den første mulighed skal du indstille `$mail_settings['recipients']`. For område- og lokaleadministratorer skal du vedligeholde deres e-mailadresser i MRBS. LDAP brugere har brug for en læsbar og korrekt tildelt e-mail-attribut, når bookeren får besked. Prøv derefter at oprette, redigere og slette begivenheder separat.

Se [nummer #3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) og [E-mail notifikationer](../admin-guide/email.md).

### Hvilken værdi skal jeg bruge til `$override_locale`?

Brug et BCP 47-sprogtag som `en`, `en-GB`, `de`, `fr` eller `es`, ikke en operativsystem-lokalitetsstreng. Serveren skal stadig have passende lokalitetsdata. På Unix-lignende systemer viser `locale -a` installerede lokaliteter.

Lad `$override_locale` stå tomt for at bruge MRBS automatisk valg. Se [nummer #3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) og [Tekst og oversættelser](../admin-guide/text-and-translations.md).

### Hvorfor er de viste tider nøjagtigt en time forkert?

Tjek i rækkefølge:

1. tidszonen for rummet og området;
2. den globale `$timezone`;
3. PHPs tidszone og tidszone-datapakke;
4. den berørte datos sommertidsbesparende overgang; og
5. om det gemte tidsstempel eller kun dets visning er forkert.

Brug en IANA tidszone såsom `Europe/Berlin`, ikke en fast UTC offset. Gamle problemer nævner versionsspecifikke formateringsløsninger; `$force_strftime` er ikke en indstilling i MRBS 1.12.2 og må ikke kopieres fra [nummer #3967](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967). Se [Fejlfinding](../operations/troubleshooting.md).

### Hvordan tilpasser eller oversætter jeg hjælpesiden og grænsefladeteksten?

Hjælpesiden i applikationen er indlæst fra `web/site_faq/`. Spansk bruger f.eks. `site_faq_es.html`; sæt `$faqfilelang = 'es'`, når sproget skal vælges eksplicit. Gem en komplet oversat fil for hvert understøttet sprog.

For korte grænsefladeændringer, brug `$vocab_override[LANG][TOKEN]` i `config.inc.php` i stedet for at redigere `web/lang/lang.*`. Tilpassede databasefelter bruger tokens såsom `entry.catering`.

Se [nummer #2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) og [Tekst og oversættelser](../admin-guide/text-and-translations.md).

## Rapporter, multisite og tilpasning

### Hvordan kan et planlagt job eksportere en rapport eller iCalendar-data?

Ikke-godkendte GET-rapporter er som standard deaktiveret. Hvis oplysningerne kan blive eksponeret på denne måde, skal du aktivere dem bevidst og begrænse dem med:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Brug en nøgle, der ikke kan gættes, en tilladelsesliste for et smalt område/rum, HTTPS og en beskyttet planlægger. Test det nøjagtige output, mens du er logget ud. En rapport-URL er faktisk en legitimationsoplysninger og kan lække gennem logfiler eller historik.

Se [nummer #3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) og [Søgning og rapporter](../user-guide/search-and-reports.md).

### Kan flere MRBS-websteder dele ét sæt tabeller?

Nej, ikke hvis deres reservationer og indstillinger skal være adskilte. Hvert websted har brug for sine egne MRBS-tabeller, enten i en separat database eller med en unik `$db_tbl_prefix` i en delt database. Koden kan deles, men bordsættene må ikke overlappe hinanden.

Opret hvert websteds tabeller med MRBS skemascripts og anvend dets præfiks konsekvent. Se [nummer #3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) og [Multisite](../operations/multisite.md).

### Er alle anmodede visninger eller temaer tilgængelige via konfiguration?

Nej. Forespørgsler som f.eks. indsættelse af ekstra rumtekst i et bestemt kalenderlayout, sammenkædning af ellers uafhængige reservationer, tilføjelse af adgangsniveauer eller udskiftning af temaarkitekturen kan kræve kodeændringer. Før du anvender en patch fra et supportproblem:

- kontrollere, om 1.12.2 allerede har et indstillings- eller forlængelsespunkt;
- holde ændringen uden for genererede og leverandørfiler;
- tilføje test for oprettelse, redigering, sletning, privatliv og tilladelser; og
- optag tilpasningen til næste opgradering.

Eksempler inkluderer [brugerdefineret visning problem #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) og [temaanmodning #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).