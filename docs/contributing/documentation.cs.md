# Vylepšete tuto příručku

Manuál je udržován jako Markdown v adresáři `docs/` a je vytvořen pomocí MkDocs.

## Místní náhled

Vytvořte virtuální prostředí a nainstalujte závislosti dokumentace:

```console
python3 -m venv .venv
. .venv/bin/activate
pip install --requirement requirements-docs.txt
mkdocs serve
```

Otevřete místní adresu vytištěnou MkDocs. Náhled se znovu sestaví, když se změní zdrojový soubor.

## Ověřte web

Před otevřením požadavku na stažení:

```console
mkdocs build --strict
```

Přísné sestavení hlásí chybějící navigační položky, neplatné odkazy zjištěné MkDocs a konfigurační varování.

## Zásady psaní

- Pište pro konkrétní úkol a publikum.
- Pokud je chování specifické pro vydání, uveďte verzi MRBS.
- Upřednostňujte testované příklady před vyčerpávajícími seznamy.
- Nikdy neuvádějte skutečné přihlašovací údaje nebo soukromé rezervační údaje.
- Propojte související úkoly namísto duplikování velkých sekcí.
- Aktualizujte všechny dostupné překlady, jakmile to bude praktické.

## Překlady

Referenčním textem je angličtina. Německé, francouzské a španělské stránky používají stejnou relativní cestu s příponou národního prostředí:

```text
installation.md
installation.de.md
installation.fr.md
installation.es.md
```

Pokud překlad chybí, stránka se vrátí do angličtiny. Překlad by měl zachovat kód, názvy nastavení, varování a odkazy při použití přirozené terminologie v cílovém jazyce.

## Rozsah

Tento strom dokumentace se zaměřuje na MRBS 1.12.2. Změny popisující pozdější vydání musí aktualizovat rozsah viditelné verze nebo být vyvinuty v sadě dokumentace pro toto vydání.