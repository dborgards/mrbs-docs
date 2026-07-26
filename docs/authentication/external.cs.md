# Externí poskytovatelé identity

MRBS 1.12.2 lze integrovat s několika existujícími systémy identity. Upřednostněte metodu, kterou již vaše organizace provozuje a podporuje.

## CAS

Nakonfigurujte hostitele CAS, port a kontext a poskytněte cestu k certifikátu důvěryhodné CA.

```php
$auth["type"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Ponechte v produkci povolenou validaci serveru.

## SAML

Podpora SAML využívá existující instalaci SimpleSAMLphp. Nakonfigurujte jeho absolutní cestu, zdroj ověřování a mapování atributů:

```php
$auth["type"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Mapujte neměnnou, jedinečnou identitu na uživatelské jméno MRBS. Otestujte nepřítomnost a změny atributu i úspěšnou cestu.

## WordPress a Joomla

Tyto metody načítají okolní CMS a znovu používají jeho účty a role. Nakonfigurujte relativní instalační cestu a explicitně namapujte uživatelské a administrátorské role.

Upgrady na CMS mohou ovlivnit integrační chování. Otestujte přihlášení MRBS po každém upgradu CMS.

## Wix

Integrace Wix používá klíč API webu a odznak nebo informace o profilu. Udržujte přihlašovací údaje API mimo úložiště a používejte nejužší dostupná oprávnění.

## Externí databáze

`db_ext` čte uživatele ze samostatné databáze SQL. Kde je to možné, nakonfigurujte vyhrazený databázový účet pouze pro čtení a vyberte správný formát hesla.

## Externí program

Metoda `ext` předává autentizační práci nakonfigurovanému spustitelnému souboru. Považujte program a každý argument za citlivý na zabezpečení. Vyhněte se interpolaci shellu, omezte oprávnění souborového systému a nikdy nezaznamenávejte hesla.

## Kontrolní seznam zavádění

- Ověřte poskytovatele identity TLS.
- Správci map explicitně.
- Testovací odhlášení a vypršení platnosti relace.
- Test zakázán a odebrání uživatelé.
- Definujte chování během výpadku poskytovatele.
- Pro chyby konfigurace si ponechte postup obnovy.