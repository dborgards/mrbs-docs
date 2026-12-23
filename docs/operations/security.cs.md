# Bezpečnost

Zabezpečení závisí na webovém serveru, PHP, databázi, konfiguraci MRBS a vybraném poskytovateli identity.

## Udržujte software aktuální

- **1.14.2** · MRBS ignoruje původní veřejně známý podpisový klíč a ve výchozím nastavení váže relace s cookies na IP adresu klienta.
- **1.14.1** · MRBS blokuje přesměrování na jiné weby přes upravené přihlašovací odkazy.
- **1.14.0** · Tato verze opravuje chyby XSS ve zprávách při importu kalendáře a v tiskovém náhledu DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Odstraňte z webového adresáře staré kopie `checklang.php`.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [Poznámky k vydání MRBS 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Udržujte PHP, databázi, webový server a operační systém v rámci podporovaných životních cyklů dodavatele.

## Ochrana konfigurace a přenosu

- Zpřístupňujte MRBS pouze přes HTTPS.
- Omezte přístup k souboru `config.inc.php`.
- Přihlašovací údaje k databázi, SMTP, LDAP a API neukládejte do verzovacího systému.
- Ověřujte protistranu TLS a název serveru.
- Při podezření na únik přihlašovací údaje změňte.

## Oprávnění k databázi

Pro běžící aplikaci použijte samostatný databázový účet a udělte mu pouze nezbytná oprávnění. Pokud je to provozně možné, používejte pro aktualizace zvláštní účet s právem měnit schéma.

Zálohy obsahují rezervační a uživatelská data a vyžadují stejnou ochranu jako produkční databáze.

## Přístup veřejnosti

Explicitně zkontrolujte chování při odhlášení:

- viditelnost detailů rezervace;
- soukromé rezervace;
- vyhledávání a veřejné sestavy;
- režim kiosku;
- export kalendářů; a
- registrační jména.

Pokud má veškerý přístup vyžadovat přihlášení, použijte nastavení `$auth['deny_public_access']`.

## Instalační soubory

Nevystavujte testovací nástroje, skripty SQL, zálohy, protokoly nebo kopie konfigurace prostřednictvím webového serveru. Soubory jako `testdata.php` jsou určeny k testování a nesmí zůstat veřejně dostupné.

## Logování

Provozní chyby protokolujte bez přihlašovacích údajů a bez obsahu soukromých rezervací. Zapisování přihlašovacích údajů je ve výchozím nastavení vypnuto a mělo by tak zůstat:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

MRBS ve výchozím nastavení maskuje v chybovém protokolu uživatelská jména, hesla a klíče pro obnovu hesla a sestavy v datech GET a POST.

## Rutinní kontrola

Pravidelně kontrolujte:

- účty správců;
- kontakty na správce oblasti a místnosti;
- klíče veřejných sestav;
- citlivé údaje poskytovatele identity;
- obnovení zálohy;
- aktualizace závislostí a vydání; a
- webové a aplikační protokoly pro neočekávaný přístup.
