# Erreserba errepikatuak

Erreserba errepikakorrek serie bat sortzen dute erreserba-inprimaki batetik. Asteko talde-bileretarako, hileroko berrikuspenetarako, irakaskuntza-aldietarako eta ohiko beste ekitaldi batzuetarako erabilgarriak dira.

## Sortu serie bat

Errepikapena erabilgarri dagoenean:

1. Sortu erreserba normalean.
2. Gaitu errepikatzeko aukera.
3. Aukeratu errepikapen-eredua eta tartea.
4. Ezarri seriearen amaiera data.
5. Berrikusi sortutako datak eta gorde.

Eskainitako eredu zehatzak konfiguratutako egutegi moduaren araberakoak dira.

## Hileko postuak

MRBS zenbakidun astegun bat eta hilabeteko azken asteguna bereizten ditu.

- **Bosgarren astelehena** agerraldia sortzen du bost asteleheneko hilabeteetan soilik.
- **Azken astelehena** laugarren astelehena erabiltzen du hilabete batek lau baino ez dituenean.

Bereizketa bera aplikatzen da hilabete amaieratik atzerako zenbatzean.

## Gatazkak eta mugak

Sortutako agerraldi bakoitza egiaztatzen da. Serie batek huts egin dezake:

- data bat edo gehiago lehendik dagoen erreserba batekin gatazkan;
- agerraldi batek eremu politika bat urratzen du;
- serieak konfiguratutako gehienezko sarrera-kopurua gainditzen du; edo
- eskatutako amaiera-data baimendutako erreserba-leihotik kanpo dago.

MRBS 1.12.2-k gehienez sortutako 366 sarrera ditu lehenetsiak. Administratzaileek `$max_rep_entrys` alda dezakete, baina muga praktiko bat mantendu behar dute ustekabeko serie handiak saihesteko.

## Aldatu edo ezabatu serie bat

Erreserba errepikatu bat editatzen edo ezabatzean, MRBS agerraldi bakarra eta seriea bereizten ditu.

Erabili agerraldi bakarreko aldaketa salbuespen baterako, esate baterako, lekuz aldatutako bilera batean. Aldatu seriea ordutegia bera aldatu denean.

!!! warning

    Iraupen luzeko serie bat ezabatu edo nabarmen aldatu aurretik, egiaztatu banakako agerraldiak dagoeneko aldatu diren ala ez. Serie osoko ekintza batek nahi baino erreserba gehiagori eragin diezaioke.