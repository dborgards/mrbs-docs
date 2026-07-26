# Trieu un mètode d'autenticació

L'autenticació respon a dues preguntes diferents:

1. **Mètode de sessió:** com MRBS obté i recorda la identitat de l'usuari.
2. **Mètode d'autenticació:** com MRBS verifica les credencials.

Els valors per defecte són sessions PHP i autenticació de base de dades:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

## Nivells d'accés

MRBS reconeix usuaris desconeguts, usuaris autenticats i administradors. L'autenticació estableix la identitat; la configuració o el backend seleccionat determina el nivell d'accés.

## Mètodes disponibles a 1.12.2

| Mètode | Utilitza quan |
| --- | --- |
| `db` | MRBS hauria de gestionar els seus propis usuaris i contrasenyes |
| `db_ext` | Els usuaris s'emmagatzemen en una altra base de dades SQL |
| `ldap` | L'organització té LDAP o Active Directory |
| `imap`, `imap_php`, `pop3`, `smtp` | Un servidor de correu verifica les credencials |
| `cas` | L'organització utilitza un servei d'inici de sessió únic CAS |
| `saml` | Un proveïdor d'identitat SAML està disponible a través de SimpleSAMLphp |
| `joomla`, `wordpress`, `wix` | MRBS hauria d'utilitzar una identitat de lloc existent |
| `config` | Una petita llista d'usuaris configurada localment és suficient |
| `ext` | Un programa extern de confiança realitza la verificació |
| `none` | No es requereix cap verificació de credencials |

!!! warning

    No seleccioneu un mètode d'autenticació només perquè és fàcil d'activar. Penseu en la propietat de la contrasenya, el cicle de vida del compte, la seguretat del transport, el mapatge de l'administrador i els procediments de recuperació.

## Guia de decisió

- Per a una instal·lació independent, comenceu amb [autenticació de la base de dades](database.md).
- Per a un directori d'organització gestionada, utilitzeu [LDAP](ldap.md).
- Per a l'inici de sessió únic establert, vegeu [proveïdors d'identitat externs](external.md).
- Evitar `config` per a instal·lacions importants o orientades a Internet.
- Ús `none` només quan les accions de reserva estan intencionadament sense restriccions i altres controls proporcionen un límit adequat.

## Prova abans del llançament

Verifiqueu l'inici de sessió, la tancament de sessió, la caducitat de la sessió, els comptes desactivats, el mapeig de l'administrador i el comportament correcte i incorrecte quan el proveïdor d'identitat no estigui disponible.

Mantingueu un camí de recuperació documentat perquè un error de configuració del proveïdor d'identitat no bloquegi permanentment tots els administradors.