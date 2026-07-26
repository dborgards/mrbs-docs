# Preguntes freqüents

Aquesta PMF resumeix les preguntes recurrents de problemes de suport de MRBS oberts i tancats. Les respostes s'han contrastat amb MRBS 1.12.2; una solució alternativa antiga no s'inclou només perquè va aparèixer una vegada en un problema.

## Com es va seleccionar aquesta PMF

La revisió va tractar problemes amb almenys una d'aquestes etiquetes: `Help`, `Help from scratch`, `LDAP help need`, `Problems with room's capacity`, `support`, `spanish help`, `support request`, `help wanted`, i `custom view help`.

El 26 de juliol de 2026, el `support request` Només el segell contenia 3.076 números: 1.590 oberts i 1.486 tancats. Molts són casos històrics importats, personalitzacions puntuals, sol·licituds de funcions o preguntes sense una resposta confirmada. A continuació només s'inclouen preguntes recurrents amb una resposta que encara és útil per a 1.12.2. Els enllaços de problemes proporcionen la procedència, no un reemplaçament de la referència de configuració actual.

## Instal·lació i diagnosi

### Per què veig una pàgina en blanc o HTTP 500?

Llegiu primer els registres d'errors del servidor web i PHP. Una pàgina en blanc és només el símptoma visible; l'error útil normalment es troba en un registre. A continuació, comproveu:

1. la versió de PHP compatible i les extensions requerides;
2. `config.inc.php` amb `php -l config.inc.php`;
3. connectivitat de la base de dades i el controlador PDO corresponent;
4. els permisos dels fitxers i la configuració activa de PHP; i
5. si la sol·licitud fallida arriba a la instal·lació MRBS prevista.

No habiliteu la visualització pública d'errors PHP en un sistema de producció i no enganxeu les credencials en un problema. Vegeu [Resolució de problemes](../operations/troubleshooting.md). L'original [cas de suport #1007](https://github.com/meeting-room-booking-system/mrbs-code/issues/1007) No tenia cap solució específica del producte confirmada, per això aquesta resposta comença amb proves dels registres locals.

### Per què falla l'inici de sessió a la base de dades al cPanel o a l'allotjament compartit?

Utilitzeu la base de dades i el nom d'usuari exactes creats pel tauler de control d'allotjament. cPanel sovint els prefixa amb el nom del compte d'allotjament. Comproveu també que l'usuari tingui privilegis en aquesta base de dades. `SQLSTATE[28000]` o "Accés denegat per a l'usuari" és un error d'autenticació de la base de dades o de concessió, no un error de taula MRBS.

Mantenir `$db_database`, `$db_login`, i `$db_password` coherent amb els valors del tauler de control. Creeu l'esquema només després que la connexió tingui èxit. Vegeu [número 3801](https://github.com/meeting-room-booking-system/mrbs-code/issues/3801) i [Instal·lació](../getting-started/installation.md).

### Per què un canvi de configuració no té cap efecte?

Comproveu que heu editat el `config.inc.php` carregat per aquest desplegament i lloc. Els valors assignats posteriorment substitueixen els anteriors. La configuració desada per a les àrees existents viu a la base de dades; canviant `areadefaults.inc.php` només canvia els valors predeterminats per a àrees noves. En mode multilloc, confirmeu el lloc seleccionat i la seva configuració. Finalment, esborreu o reinicieu l'emmagatzematge a la memòria cau del codi operatiu PHP si escau.

Vegeu [config.inc.php en profunditat](../admin-guide/config-file.md) i [Resolució de problemes](../operations/troubleshooting.md).

## Inici de sessió i LDAP

### Com puc demanar als usuaris que iniciïn sessió abans que vegin el calendari?

Conjunt:

```php
$auth['deny_public_access'] = true;
```

Proveu la visualització tancada en una finestra privada del navegador. Aquesta configuració bloqueja l'accés al calendari públic; no tria ni configura el backend d'autenticació. Vegeu [número 3979](https://github.com/meeting-room-booking-system/mrbs-code/issues/3979) i [Usuaris i permisos](../admin-guide/users-and-permissions.md).

### Per què MRBS diu que falta l'extensió PHP LDAP?

Instal·leu o activeu l'extensió LDAP per al temps d'execució PHP utilitzat pel servidor web i, a continuació, reinicieu aquest temps d'execució. PHP de línia d'ordres i PHP del servidor web poden carregar diferents `php.ini` fitxers, així que verifiqueu el temps d'execució web en lloc de confiar-hi només `php -m`. El nom exacte del paquet i l'ordre de reinici depenen del sistema operatiu i de la instal·lació de PHP.

Vegeu [número 1022](https://github.com/meeting-room-booking-system/mrbs-code/issues/1022) i [Autenticació LDAP](../authentication/ldap.md).

### Com puc trobar el DN base LDAP i el DN d'usuari correctes?

No deduïu l'arbre de directoris del nom d'una organització. Consulteu-lo amb un client LDAP com ara `ldapsearch`, utilitzant el mateix servidor, mode TLS, DN base, identitat de cerca i atribut de nom d'usuari que utilitzarà MRBS. Active Directory utilitza habitualment `sAMAccountName`; OpenLDAP utilitza habitualment `uid`, però l'esquema del directori és autoritzat.

Proveu la identitat de cerca per separat de l'enllaç d'usuari final i mai publiqueu contrasenyes d'enllaç. Un DN incorrecte va ser la causa principal [número 1083](https://github.com/meeting-room-booking-system/mrbs-code/issues/1083).

### Com es pot limitar l'accés LDAP a un grup?

Ús `$ldap_filter` per decidir quins usuaris del directori poden accedir a MRBS. Per a un disseny d'Active Directory on la pertinença s'emmagatzema a l'objecte d'usuari, un filtre pot coincidir `memberof`. Per a un disseny d'estil OpenLDAP on la pertinença s'emmagatzema en objectes de grup, configureu `$ldap_filter_base_dn`, `$ldap_filter_user_attr`, i un adequat `$ldap_filter`.

Utilitzeu el DN exacte i els noms dels atributs del directori, proveu un compte permès i un de rebutjat i confirmeu com es comporten els grups imbricats. Aquests filtres d'accés estan separats `$ldap_admin_group_dn`, que identifica els administradors de MRBS. Vegeu [número 2033](https://github.com/meeting-room-booking-system/mrbs-code/issues/2033) i [Autenticació LDAP](../authentication/ldap.md).

### L'inici de sessió LDAP funciona; per què l'usuari no és un administrador de MRBS?

Quan `$ldap_admin_group_dn` està establert, MRBS utilitza aquest grup en lloc de `$auth['admin']`. Confirmeu:

- el grup complet DN;
- `$ldap_group_member_attrib` — `memberof` per defecte;
- que la identitat de cerca LDAP pot llegir els atributs de pertinença de l'usuari; i
- si el directori retorna pertinença directa o imbricada.

Activeu temporalment els diagnòstics LDAP només en un entorn de prova protegit i elimineu-los després. En [número 3943](https://github.com/meeting-room-booking-system/mrbs-code/issues/3943), la identitat de cerca no va poder llegir inicialment la informació del grup requerida.

### Per què pot fallar LDAP després d'una actualització de MRBS encara que l'enllaç de contrasenya funciona?

És possible que l'MRBS actual hagi de cercar el DN d'un usuari i atributs com ara el nom de visualització o el correu electrònic. Si la cerca anònima no està disponible, configureu:

```php
$ldap_dn_search_attrib = 'sAMAccountName'; // use the directory's real attribute
$ldap_dn_search_dn = 'search-account@example.org';
$ldap_dn_search_password = 'read-from-a-protected-secret';
```

Doneu a la identitat de cerca només els permisos de lectura que necessita. Mantingueu la seva contrasenya fora de l'arrel del document i inclogueu-la des d'un fitxer de configuració protegit. Vegeu [número 3895](https://github.com/meeting-room-booking-system/mrbs-code/issues/3895).

### Pot MRBS cercar més d'un directori LDAP?

Sí. Molts paràmetres LDAP, inclòs `$ldap_host`, `$ldap_port`, `$ldap_base_dn`, i els atributs de cerca, poden ser matrius. Si un paràmetre LDAP apte per a matriu és una matriu, cada paràmetre amb capacitat per a matriu ha de tenir el mateix nombre d'elements, un per directori.

Proveu l'inici de sessió, la cerca d'atributs, els filtres d'accés i el mapeig de l'administrador per a cada directori. Vegeu [número 3981](https://github.com/meeting-room-booking-system/mrbs-code/issues/3981) i la secció LDAP a `systemdefaults.inc.php`.

## Reserves, habitacions i permisos

### Per què un camp de reserva personalitzat funciona per a una reserva però falla per a una sèrie?

Cada columna de reserva personalitzada ha d'existir a les dues `entry` i `repeat` taules amb el mateix nom, tipus, longitud, nul·litat i per defecte. Tracteu les dues columnes com un canvi d'esquema.

Vegeu [número 3986](https://github.com/meeting-room-booking-system/mrbs-code/issues/3986) i [Camps personalitzats](../admin-guide/custom-fields.md).

### La capacitat de l'habitació impedeix una reserva amb massa participants?

No. L'habitació `capacity` el valor són les metadades de la sala que MRBS mostra; no es compara automàticament amb el recompte d'assistents d'una reserva. Si un lloc ha d'aplicar aquesta regla, afegiu-hi un camp personalitzat de recompte de participants idèntic `entry` i `repeat`i, a continuació, implementeu i manteniu la validació del costat del servidor. La validació del client només és insuficient.

Si el registre està habilitat, la seva capacitat d'esdeveniment controla el registre d'aquest esdeveniment; no selecciona automàticament una habitació de mida adequada. Vegeu [número 1055](https://github.com/meeting-room-booking-system/mrbs-code/issues/1055), [Zones i habitacions](../admin-guide/areas-and-rooms.md), i [Camps personalitzats](../admin-guide/custom-fields.md).

### Una zona pot utilitzar franges de 30 minuts al matí i de 15 minuts més tard?

No mitjançant la configuració d'àrea estàndard. Una àrea té una resolució única. Utilitzeu la resolució més petita necessària durant tot el dia o creeu àrees separades quan els recursos i el model operatiu ho permetin. Una resolució que depèn del temps requereix una personalització de codi mantinguda.

Vegeu [número 4011](https://github.com/meeting-room-booking-system/mrbs-code/issues/4011).

### Per què un creador de reserves no pot veure Editar o Suprimir?

Consulteu la política de reserves de l'àrea existent a través de **Habitacions**. Els límits i regles d'edició anticipada/futura per a reserves anteriors poden eliminar aquestes accions fins i tot del creador. Confirmeu també la identitat d'inici de sessió, la propietat, l'estat de l'administrador i si l'element és una ocurrència o una sèrie.

Canviant `areadefaults.inc.php` no actualitza una àrea existent. Vegeu [número 3994](https://github.com/meeting-room-booking-system/mrbs-code/issues/3994) i [Polítiques de reserves](../admin-guide/booking-policies.md).

### Les habitacions seleccionades en una reserva multihabitació estan enllaçades permanentment?

No. MRBS crea entrades de reserva separades. Si un s'edita o se suprimeix més tard, els altres no són un grup enllaçat durador. No copieu una llista generada de totes les sales seleccionades a cada descripció tret que el lloc també mantingui aquesta llista durant les operacions de creació, edició i supressió.

Vegeu [número 2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223).

### Puc afegir més nivells d'accés o donar accés només als informes d'un rol personalitzat?

L'MRBS estàndard utilitza els nivells d'accés 0, 1 i 2. Els rols numèrics addicionals i els permisos específics de la pàgina requereixen una personalització d'autorització local, proves i revisió després de cada actualització. Un pedaç d'un problema antic no és una opció de configuració compatible.

Preferiu la delegació estàndard d'àrea/sala i els informes públics amb llistes d'autorització limitades quan compleixin el requisit. Vegeu [número 3999](https://github.com/meeting-room-booking-system/mrbs-code/issues/3999) i [Usuaris i permisos](../admin-guide/users-and-permissions.md).

## Correu electrònic, idioma i hora

### Per què la depuració de correu electrònic informa "Sense destinataris"?

Activa almenys un rol de destinatari previst:

```php
$mail_settings['admin_on_bookings'] = true;
$mail_settings['area_admin_on_bookings'] = true;
$mail_settings['room_admin_on_bookings'] = true;
$mail_settings['booker'] = true;
```

Per a la primera opció, establiu `$mail_settings['recipients']`. Per als administradors d'àrea i sales, manteniu les seves adreces de correu electrònic a MRBS. Els usuaris de LDAP necessiten un atribut de correu electrònic llegible i mapat correctament quan s'avisa la reserva. A continuació, proveu de crear, editar i suprimir esdeveniments per separat.

Vegeu [número 3795](https://github.com/meeting-room-booking-system/mrbs-code/issues/3795) i [Notificacions per correu electrònic](../admin-guide/email.md).

### Per a quin valor he d'utilitzar `$override_locale`?

Utilitzeu una etiqueta d'idioma BCP 47 com ara `en`, `en-GB`, `de`, `fr`, o `es`, no una cadena de configuració regional del sistema operatiu. El servidor encara ha de tenir les dades locals adequades. En sistemes semblants a Unix, `locale -a` mostra les configuracions locals instal·lades.

marxar `$override_locale` buit per utilitzar la selecció automàtica MRBS. Vegeu [número 3984](https://github.com/meeting-room-booking-system/mrbs-code/issues/3984) i [Text i traduccions](../admin-guide/text-and-translations.md).

### Per què es mostren les hores exactament una hora incorrectes?

Comproveu, per ordre:

1. la zona horària de l'habitació i la zona;
2. el global `$timezone`;
3. el paquet de dades de zona horària i zona horària de PHP;
4. la transició a l'horari d'estiu de la data afectada; i
5. si la marca de temps emmagatzemada o només la seva visualització és incorrecta.

Utilitzeu una zona horària IANA com ara `Europe/Berlin`, no un desplaçament UTC fix. Els problemes antics mencionen solucions alternatives de format específic de la versió; `$force_strftime` no és una configuració a MRBS 1.12.2 i no s'ha de copiar [número 3967](https://github.com/meeting-room-booking-system/mrbs-code/issues/3967). Vegeu [Resolució de problemes](../operations/troubleshooting.md).

### Com personalitzo o tradueixo la pàgina d'ajuda i el text de la interfície?

La pàgina d'ajuda de l'aplicació es carrega des de `web/site_faq/`. Per exemple, els usos del castellà `site_faq_es.html`; conjunt `$faqfilelang = 'es'` quan l'idioma s'ha de seleccionar explícitament. Conserveu un fitxer traduït complet per a cada idioma compatible.

Per a canvis breus d'interfície, utilitzeu `$vocab_override[LANG][TOKEN]` en `config.inc.php` en lloc d'editar `web/lang/lang.*`. Els camps de base de dades personalitzats utilitzen testimonis com ara `entry.catering`.

Vegeu [número 2432](https://github.com/meeting-room-booking-system/mrbs-code/issues/2432) i [Text i traduccions](../admin-guide/text-and-translations.md).

## Informes, multilloc i personalització

### Com pot un treball programat exportar un informe o dades d'iCalendar?

Els informes GET no autenticats estan desactivats de manera predeterminada. Si la informació es pot exposar d'aquesta manera, habiliteu-les de manera deliberada i restringiu-les amb:

```php
$report_unauthenticated_get_enabled = true;
$report_keys_enabled = true;
$report_keys = ['a-long-random-secret'];
$report_open_areas = [1];
$report_open_rooms = [];
```

Utilitzeu una clau inimaginable, una llista d'espais/sala estreta, HTTPS i un programador protegit. Proveu la sortida exacta amb la sessió tancada. L'URL d'un informe és efectivament una credencial i pot filtrar-se als registres o a l'historial.

Vegeu [número 3742](https://github.com/meeting-room-booking-system/mrbs-code/issues/3742) i [Recerca i informes](../user-guide/search-and-reports.md).

### Poden diversos llocs MRBS compartir un conjunt de taules?

No, no si les seves reserves i la seva configuració han de ser independents. Cada lloc necessita les seves pròpies taules MRBS, ja sigui en una base de dades independent o amb una única `$db_tbl_prefix` en una base de dades compartida. El codi es pot compartir, però els conjunts de taules no s'han de solapar.

Creeu les taules de cada lloc amb els scripts d'esquema MRBS i apliqueu-ne el prefix de manera coherent. Vegeu [número 3917](https://github.com/meeting-room-booking-system/mrbs-code/issues/3917) i [Multilloc](../operations/multisite.md).

### Cada vista o tema sol·licitat està disponible mitjançant la configuració?

No. Les sol·licituds, com ara inserir text de sala addicional en un disseny de calendari concret, enllaçar reserves independents, afegir nivells d'accés o substituir l'arquitectura del tema poden requerir canvis de codi. Abans d'aplicar un pegat d'un problema de suport:

- comproveu si 1.12.2 ja té un punt de configuració o d'extensió;
- mantenir el canvi fora dels fitxers generats i del proveïdor;
- afegir proves per crear, editar, suprimir, privadesa i permisos; i
- enregistreu la personalització per a la propera actualització.

Alguns exemples inclouen [problema de vista personalitzada #2223](https://github.com/meeting-room-booking-system/mrbs-code/issues/2223) i [Sol·licitud del tema #22](https://github.com/meeting-room-booking-system/mrbs-code/issues/22).