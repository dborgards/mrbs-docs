# LDAP ověření

Ověření LDAP ověřuje MRBS uživatele proti adresáři LDAP, jako je OpenLDAP nebo Microsoft Active Directory.

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Musí být nainstalováno rozšíření PHP LDAP.

## Nastavení připojení

Nakonfigurujte adresářové servery, verzi protokolu, zabezpečení přenosu, základní rozlišovací název a vyhledávací filtry v `config.inc.php`. Před změnou zkopírujte příslušná nastavení LDAP z `systemdefaults.inc.php`.

Preferujte šifrovaný přenos:

- LDAPS tam, kde je podporován; nebo
- LDAP pomocí StartTLS.

Nainstalujte a ověřte řetězec certifikátů adresářového serveru. Pokud chcete vyřešit problém s certifikátem, nezakazujte ověřování.

## Vyhledávání uživatelů

Přihlašovací jméno se nachází pomocí nakonfigurovaného uživatelského atributu a filtru. Rozvržení adresářů se liší, takže otestujte:

- normální uživatel;
- správce;
- uživatel mimo povolenou organizační jednotku;
- deaktivovaný účet; a
- uživatelské jméno obsahující platné jiné znaky než ASCII, je-li to vhodné.

## Skupiny a správci

MRBS může používat atributy adresáře a členství ve skupinách k identifikaci nebo popisu uživatelů. Zajistěte, aby chování vnořené skupiny odpovídalo vašemu adresáři a dokumentu, které skupiny udělují správu MRBS.

## Mapování atributů

Volitelná mapování mohou načíst e-mailové adresy a zobrazovaná jména:

```php
$ldap_get_user_email = true;
$ldap_email_attrib = 'mail';
$ldap_name_attrib = 'cn';
```

Názvy atributů a vrácené formáty se mezi implementacemi LDAP liší.

## Bezpečné odstraňování problémů

LDAP možnosti ladění mohou odhalit podrobnosti o adresáři. Povolte je pouze pro omezený test, omezte přístup k výstupu a ihned poté je deaktivujte.

Když se přihlášení nezdaří, před změnou vyhledávacích filtrů nebo přihlašovacích údajů zkontrolujte přenos a certifikáty.