# Ověření databáze

Výchozí metoda `db` ukládá uživatele, hash hesel, pole profilu a úrovně přístupu do databáze MRBS.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Počáteční správce

Při prázdné instalaci vás MRBS vyzve k zadání prvního účtu správce. Poté administrátoři spravují uživatele prostřednictvím webového rozhraní.

## Správa uživatelů

Ověření databáze podporuje:

- vytvoření a odstranění uživatele;
- úrovně přístupu správce;
- změny a resetování hesla;
- pole profilu, jako je zobrazované jméno a e-mail; a
- ochrana vybraných polí před uživatelskými úpravami.

Výchozí chráněná pole jsou:

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

## Obnovení hesla

Obnovení hesla závisí na platné uživatelské e-mailové adrese a správně nakonfigurované odchozí poště. Resetovací klíč má omezenou životnost:

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Než se na něj spolehnete při obnovení účtu, otestujte celý proces resetování.

## Smazání uživatele

MRBS může zabránit smazání uživatelů, na které odkazují rezervace:

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

To může zachovat integritu atribuce a přehledů. Rozhodněte se, zda vaše zásady uchovávání a ochrany osobních údajů upřednostňují zachování záznamu účtu nebo odstranění osobních údajů.

## Provozní vedení

- Dejte každé osobě individuální účet.
- Nesdílejte přihlašovací údaje správce.
- Chraňte doručování pošty používané pro resetování hesla.
- Pravidelně kontrolujte administrátorské účty.
- Zálohujte databázi, protože obsahuje úplné úložiště identit.