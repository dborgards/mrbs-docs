# Erreserba errepikatuak

Erreserba errepikariek serie bat sortzen dute erreserba-inprimaki bakar batetik. Asteko talde-bileretarako, hileroko berrikuspenetarako, irakaskuntza-aldietarako eta ohiko beste ekitaldi batzuetarako erabilgarriak dira.

## Sortu serie bat

Errepikapena erabilgarri dagoenean:

1. Sortu erreserba normalean.
2. Gaitu errepikatzeko aukera.
3. Aukeratu errepikapen-eredua eta tartea.
4. Ezarri seriearen amaiera data.
5. Berrikusi sortutako datak eta gorde.

Eskainitako eredu zehatzak konfiguratutako egutegi moduaren araberakoak dira.

## Hileko posizioak

MRBSk zenbakidun astegun bat eta hileko azken asteguna bereizten ditu.

- **Bosgarren astelehenak** agerraldi bat sortzen du bost astelehen dituzten hilabeteetan soilik.
- **Azken astelehenak** laugarren astelehena erabiltzen du hilabeteak lau baino ez dituenean.

Bereizketa bera aplikatzen da hilabete amaieratik atzerako zenbatzean.

## Gatazkak eta mugak

Sortutako agerraldi bakoitza egiaztatzen da. Serie batek huts egin dezake:

- data bat edo gehiago lehendik dagoen erreserba batekin gatazkan daudelako;
- agerraldi batek eremuaren politika urratzen duelako;
- serieak konfiguratutako gehienezko sarrera-kopurua gainditzen du; edo
- eskatutako amaiera-data baimendutako erreserba-leihotik kanpo dago.

MRBS 1.12.2 bertsioak, lehenespenez, gehienez 366 sarrera sortzea onartzen du. Administratzaileek `$max_rep_entrys` alda dezakete, baina muga praktiko bat mantendu behar dute ustekabeko serie handiak saihesteko.

## Aldatu edo ezabatu serie bat

Erreserba errepikari bat editatzean edo ezabatzean, MRBSk agerraldi bakarra eta serie osoa bereizten ditu.

Erabili agerraldi bakarreko aldaketa salbuespen baterako, esate baterako, lekuz aldatutako bilera batean. Aldatu seriea ordutegia bera aldatu denean.

!!! warning

    Iraupen luzeko serie bat ezabatu edo nabarmen aldatu aurretik, egiaztatu banakako agerraldiak dagoeneko aldatu diren ala ez. Serie osoko ekintza batek nahi baino erreserba gehiagori eragin diezaioke.
