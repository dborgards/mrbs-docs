# Oblasti a místnosti

Oblasti a místnosti jsou jádrem instalace MRBS.

## Naplánujte si hierarchii

Použijte oblast pro prostředky, které sdílejí chování plánování. Mezi dobré hranice oblasti patří:

- budova nebo kampus;
- časové pásmo;
- oddělení s vlastními správci;
- harmonogram nebo časové rozlišení; nebo
- společné zásady rezervace a ochrany osobních údajů.

Použijte místnosti pro jednotlivé zdroje, které si lidé rezervují.

## Nastavení oblasti

Správa oblasti řídí nastavení, jako jsou:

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

    `areadefaults.inc.php` výchozí dodávky pro **nové** oblasti. Jeho změna neaktualizuje stávající oblasti. Upravte stávající oblasti pomocí **Pokoje**.

## Nastavení místnosti

Dejte každému pokoji jedinečný, rozpoznatelný název. Popisy mohou zahrnovat pokyny pro kapacitu, vybavení, dostupnost nebo umístění.

Kontaktní pole správce lze použít pro oznámení a delegovanou správu. Udržujte adresy aktuální, zvláště když správci oblastí nebo místností dostávají zprávy o rezervaci.

## Režim období

Režim období nahrazuje hodiny pojmenovanými sloty, jako jsou lekce nebo směny. Definujte období v konfiguraci před vytvořením nebo změnou oblasti, která je používá.

Změny v aktuálním jízdním řádu mohou ovlivnit způsob zobrazení stávajících rezervací. Naplánujte a otestujte významné změny období před jejich použitím ve výrobě.

## Vlastní pole místnosti

MRBS může zobrazit další databázové sloupce v místnostech. Vlastní pole vyžadují změnu schématu a konfiguraci pro štítky nebo možnosti výběru.

Nejprve zálohujte databázi a postupujte podle pravidel pro vlastní pole v původním dokumentu `INSTALL` pro MRBS 1.12.2.