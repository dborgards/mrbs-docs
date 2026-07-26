# Opakující se rezervace

Opakované rezervace vytvářejí sérii z jednoho rezervačního formuláře. Jsou užitečné pro týdenní týmové schůzky, měsíční recenze, výuková období a další pravidelné akce.

## Vytvořte sérii

Když je k dispozici opakování:

1. Normálně vytvořte rezervaci.
2. Povolte možnost opakování.
3. Vyberte vzor opakování a interval.
4. Nastavte datum ukončení série.
5. Zkontrolujte vygenerovaná data a uložte.

Přesné nabízené vzory závisí na nakonfigurovaném režimu kalendáře.

## Měsíční pozice

MRBS rozlišuje mezi očíslovaným dnem v týdnu a posledním dnem v týdnu v měsíci.

- **Páté pondělí** vytvoří výskyt pouze v měsících, které obsahují pět pondělí.
- **Poslední pondělí** používá čtvrté pondělí, když má měsíc pouze čtyři.

Stejné rozlišení platí při počítání zpětně od konce měsíce.

## Konflikty a limity

Každý vygenerovaný výskyt je kontrolován. Série může selhat, když:

- jedno nebo více dat je v konfliktu s existující rezervací;
- událost porušuje politiku oblasti;
- série překračuje nakonfigurovaný maximální počet záznamů; nebo
- požadované datum ukončení je mimo povolené okno rezervace.

MRBS 1.12.2 výchozí maximální počet 366 generovaných záznamů. Správci mohou změnit `$max_rep_entrys`, ale měli by zachovat praktický limit, aby se zabránilo náhodným velkým sériím.

## Změňte nebo odstraňte sérii

Při editaci nebo mazání opakované rezervace MRBS rozlišuje mezi jedním výskytem a sérií.

Pro výjimku, jako je přesunutá schůzka, použijte změnu s jedním výskytem. Změňte sérii, když se změní samotný plán.

!!! warning

    Před odstraněním nebo podstatnou změnou dlouhotrvající série ověřte, zda již nebyly jednotlivé výskyty upraveny. Akce pro celou sérii může ovlivnit více rezervací, než bylo zamýšleno.