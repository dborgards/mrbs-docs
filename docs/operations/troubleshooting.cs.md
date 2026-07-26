# Odstraňování problémů

Začněte příznakem a poté ověřte příslušnou vrstvu bez odhalení přihlašovacích údajů.

## Prázdná stránka nebo chyba serveru

1. Zkontrolujte webový server a PHP protokoly chyb.
2. Potvrďte, že verze PHP splňuje požadavek.
3. Zkontrolujte syntaxi PHP:

   ```console
   php -l config.inc.php
   ```

4. Ověřte oprávnění k souboru a cestu k PHP.
5. Potvrďte, že jsou načtena požadovaná rozšíření.

## Připojení k databázi se nezdařilo

Zkontrolujte `$dbsys`, hostitele, port, název databáze, uživatelské jméno, heslo a předponu tabulky. Potvrďte, že je nainstalován odpovídající ovladač PDO a otestujte přístup k síti nebo soketu z hostitele aplikace.

Nevkládejte produkční pověření do problému.

## Přihlášení se nezdařilo

Zjistěte, zda je chyba ve zpracování relace nebo ověření pověření. Poté zkontrolujte:

- nakonfigurované `$auth["session"]` a `$auth["type"]`;
- dostupnost poskytovatele identity a TLS;
- uživatelské filtry, role, skupiny nebo atributy;
- deaktivované nebo vypršené účty; a
- PHP rozšíření vyžadovaná backendem.

Pro přístup správce si ponechte samostatný postup obnovení.

## Časy jsou špatné

Ověřte časové pásmo místnosti, časové pásmo oblasti, globální časové pásmo `$timezone`, PHP a přechod na letní čas. Použijte časové pásmo místností, ne nutně server nebo správce.

## Email nepřichází

Ověřte povolenou událost a roli příjemce, poté zkontrolujte adresu odesílatele, backend, přenos SMTP, autentizaci, TLS a protokoly poštovního serveru. Vytvořit, změnit a odstranit samostatně otestujte.

## Změna konfigurace nemá žádný účinek

Mezi běžné příčiny patří:

- editace výchozího souboru místo `config.inc.php`;
- změna výchozích hodnot oblasti, když má stávající oblast nastavení databáze;
- úprava jiného nasazení nebo webu v režimu více míst;
- PHP mezipaměť operačních kódů; a
- pozdější přiřazení konfigurace přepíše dřívější.

## Sbírejte užitečnou diagnostiku

Zaznamenejte verzi MRBS, verzi PHP, typ databáze, seznam relevantních rozšíření, přesnou chybu, dotčenou stránku a minimální reprodukci. Upravte přihlašovací údaje, identifikátory relací, e-mailové adresy a údaje o soukromých rezervacích.