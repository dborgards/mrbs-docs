# Bezpečnost

Zabezpečení závisí na webovém serveru, PHP, databázi, konfiguraci MRBS a vybraném poskytovateli identity.

## Udržujte software aktuální

MRBS 1.12.2 obsahuje opravy zabezpečení, včetně ochrany proti otevřenému přesměrování a padělání požadavků na straně serveru. Sledování pozdějších vydání a bezpečnostních doporučení místo toho, aby bylo 1.12.2 považováno za trvale aktuální.

Udržujte PHP, databázi, webový server a operační systém v rámci podporovaných životních cyklů dodavatele.

## Chraňte konfiguraci a přepravu

- Podávejte MRBS více než HTTPS.
- Omezit přístup na `config.inc.php`.
- Udržujte databázi, SMTP, LDAP a přihlašovací údaje API mimo kontrolu zdroje.
- Ověřte TLS vrstevníky a názvy hostitelů.
- Otočte přihlašovací údaje po podezření na expozici.

## Oprávnění k databázi

Použijte vyhrazený účet runtime databáze. Udělte pouze oprávnění, která aplikace vyžaduje. Pokud je to z provozního hlediska praktické, použijte pro upgrady samostatný účet pro změnu schématu.

Zálohy obsahují rezervační a uživatelská data a vyžadují stejnou ochranu jako produkční databáze.

## Přístup veřejnosti

Explicitně zkontrolujte chování při odhlášení:

- viditelnost detailů rezervace;
- soukromé rezervace;
- vyhledávání a veřejné zprávy;
- režim kiosku;
- export kalendářů; a
- registrační jména.

Použijte `$auth['deny_public_access']`, pokud by veškerý přístup měl vyžadovat relaci.

## Instalační soubory

Nevystavujte testovací nástroje, skripty SQL, zálohy, protokoly nebo kopie konfigurace prostřednictvím webového serveru. Soubory jako `testdata.php` jsou určeny k testování a nesmí zůstat veřejně dostupné.

## Logování

Protokolujte provozní chyby bez přihlašovacích údajů nebo obsahu soukromých rezervací. Protokolování pověření je ve výchozím nastavení zakázáno a mělo by zůstat zakázáno:

```php
$auth['log_credentials'] = false;
```

## Rutinní kontrola

Pravidelně kontrolujte:

- administrátorské účty;
- kontakty na správce oblasti a místnosti;
- klíče veřejné zprávy;
- tajemství poskytovatele identity;
- obnovení zálohy;
- aktualizace závislostí a vydání; a
- webové a aplikační protokoly pro neočekávaný přístup.