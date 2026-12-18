# Oblasti a místnosti

Oblasti a místnosti jsou jádrem instalace MRBS.

## Naplánujte si hierarchii

Do jedné oblasti seskupte zdroje, které mají společná pravidla plánování. Oblast může být vymezena například podle:

- budova nebo kampus;
- časové pásmo;
- oddělení s vlastními správci;
- rozvrhu nebo časového rozlišení;
- společných pravidel rezervací a ochrany osobních údajů.

Použijte místnosti pro jednotlivé zdroje, které si lidé rezervují.

## Nastavení oblastí

V nastavení oblasti lze určit například:

- časové pásmo;
- plánování na základě času nebo období;
- otevírací a zavírací časy;
- rozlišení časového slotu a výchozí doba trvání;
- okna pro předběžnou rezervaci a zrušení;
- maximální doba rezervace a limity použití;
- soukromí;
- schválení, upomínky a potvrzení;
- registrace; a
- výchozí typ rezervace.

Nastavení uložená pro existující oblast jsou uložena v databázi.

!!! important

    Soubor `areadefaults.inc.php` poskytuje výchozí hodnoty pro **nové** oblasti. Jeho změnou se stávající oblasti neaktualizují. Ty upravte v části **Místnosti**.

## Nastavení místnosti

Každé místnosti dejte jedinečný a snadno rozpoznatelný název. V popisu můžete uvést kapacitu, vybavení, bezbariérový přístup nebo umístění.

Kontaktní údaje správce lze použít pro oznámení a delegovanou správu. Udržujte je aktuální, zejména pokud správci oblastí nebo místností dostávají zprávy o rezervacích.

## Režim období

Režim období nahrazuje konkrétní časy pojmenovanými bloky, například vyučovacími hodinami nebo směnami. Období definujte v konfiguraci dříve, než vytvoříte nebo upravíte oblast, která je používá.

Změny používaného rozvrhu mohou ovlivnit zobrazení stávajících rezervací. Významné změny období proto před nasazením do produkčního prostředí naplánujte a otestujte.

## Vlastní pole místnosti

MRBS může u místností zobrazovat další databázové sloupce. Vlastní pole vyžadují změnu schématu a nastavení popisků nebo možností výběru.

Nejprve zálohujte databázi a postupujte podle pravidel pro vlastní pole v původním dokumentu [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/INSTALL.md) pro MRBS 1.13.3.
