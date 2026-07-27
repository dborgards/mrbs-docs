# Opakující se rezervace

Opakovaná rezervace vytvoří z jednoho formuláře celou sérii. Hodí se pro týdenní týmové schůzky, měsíční porady, výukové bloky a další pravidelné události.

## Vytvořte sérii

Když je k dispozici opakování:

1. Normálně vytvořte rezervaci.
2. Povolte možnost opakování.
3. Vyberte vzor opakování a interval.
4. Nastavte datum ukončení série.
5. Zkontrolujte vygenerovaná data a uložte.

Nabídka způsobů opakování závisí na nastaveném režimu kalendáře.

## Měsíční pozice

MRBS rozlišuje mezi očíslovaným dnem v týdnu a posledním dnem v týdnu v měsíci.

- **Páté pondělí** vytvoří výskyt pouze v měsících, které obsahují pět pondělí.
- **Poslední pondělí** používá čtvrté pondělí, když má měsíc pouze čtyři.

Stejné rozlišení platí při počítání zpětně od konce měsíce.

## Konflikty a limity

Každý vygenerovaný výskyt se kontroluje samostatně. Vytvoření série může selhat, pokud:

- jedno nebo více dat je v konfliktu s existující rezervací;
- událost porušuje pravidla dané oblasti;
- série překračuje nakonfigurovaný maximální počet záznamů; nebo
- požadované datum ukončení je mimo povolené okno rezervace.

MRBS 1.12.2 ve výchozím nastavení vytváří nejvýše 366 záznamů. Správci mohou hodnotu `$max_rep_entrys` změnit, měli by však zachovat rozumný limit, aby uživatelé omylem nevytvářeli příliš rozsáhlé série.

## Změňte nebo odstraňte sérii

Při editaci nebo mazání opakované rezervace MRBS rozlišuje mezi jedním výskytem a sérií.

U výjimky, například přesunuté schůzky, upravte pouze jeden výskyt. Celou sérii změňte tehdy, když se mění samotný rozvrh.

!!! warning

    Před odstraněním nebo podstatnou změnou dlouhotrvající série ověřte, zda již nebyly jednotlivé výskyty upraveny. Akce pro celou sérii může ovlivnit více rezervací, než bylo zamýšleno.
