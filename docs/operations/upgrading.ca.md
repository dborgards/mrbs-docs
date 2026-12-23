# Actualització

Planifiqueu una actualització de MRBS com a canvi d'aplicació i base de dades.

## Abans de l'actualització

1. Llegiu les notes de totes les versions incloses en el salt d'actualització.
2. Feu una còpia de seguretat de la base de dades i comproveu que es pugui restaurar.
3. Feu una còpia de seguretat de `config.inc.php`, dels temes personalitzats, dels fitxers de preguntes freqüents del lloc i de qualsevol altre canvi local.
4. Anoteu la configuració actual de PHP, de la base de dades, de l'autenticació i del correu.
5. Programeu una finestra de manteniment per als sistemes de producció.

!!! warning

    No sobreescriviu la instal·lació suposant que els canvis locals es conservaran. Compareu la configuració amb el nou fitxer de mostra i torneu a aplicar intencionadament les personalitzacions necessàries.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Notes de la versió MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sessions amb galetes](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Si `$auth['session_cookie']['secret']` no està definit, és buit o conserva el valor predeterminat antic, MRBS genera una clau de signatura aleatòria i la desa a la base de dades. Els usuaris han de tornar a iniciar sessió.
- Ara s’aplica `$auth['session_cookie']['include_ip']`. Amb el valor predeterminat (`true`), canviar d’adreça IP obliga a tornar a iniciar sessió. Feu servir `false` només si els canvis freqüents dificulten l’accés.

## 1.14.0 → 1.14.1 {#calendar-url}

**Importar un calendari per URL**

Feu servir l’URL HTTP o HTTPS final. El nom de l’amfitrió s’ha de resoldre només en adreces IP públiques i el servidor web s’hi ha de poder connectar directament. MRBS no segueix redireccions.

Si el calendari és en una intranet o en una adreça privada, baixeu-lo i importeu-lo com a fitxer.

## 1.13.x → 1.14.0

- Elimineu qualsevol còpia antiga de `checklang.php` del directori web. Executeu [`check_language.php`](../admin-guide/text-and-translations.md) en una còpia de prova. Només hi poden accedir els administradors inclosos a `$auth['check_language_users']`.
- El mètode [`config`](../authentication/index.md) ja no inclou comptes d’exemple. Definiu els vostres usuaris a `$auth['user']` dins de `config.inc.php`.
- Per defecte, l’autenticació [LDAP](../authentication/ldap.md) amb contrasenya requereix LDAPS o StartTLS. Si falla StartTLS, sempre es rebutja la connexió.
- [POP3](../authentication/external.md#pop3) amb USER/PASS requereix per defecte una connexió xifrada.
- [SMTP](../admin-guide/email.md) amb autenticació requereix TLS per defecte. Si `$smtp_settings['secure']` és buit, s’utilitza STARTTLS.

!!! warning

    Manteniu aquestes excepcions desactivades. Activar-les pot exposar les contrasenyes a la xarxa.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Amb `db`, restablir la contrasenya requereix l’URL públic complet a `$url_base`, amb protocol, servidor i camí. Si falta, s’amaga l’enllaç i les sol·licituds tornen a l’inici de sessió.

```php
$url_base = "https://example.org/mrbs";
```

- Amb `ext` i `nw`, passeu els arguments amb espais en una matriu. Les cadenes es divideixen pels espais en blanc, fins i tot entre cometes.
- En exportar a CSV, s’afegeix un apòstrof davant dels textos que comencen per `=`, `+`, `-`, `@`, `TAB`, `CR`. Els números no canvien.
- Suprimiu `$clipped`. La vista mensual encara fa servir `$clipped_month`.

[Programa extern](../authentication/external.md) · [Recerca i informes](../user-guide/search-and-reports.md)

## Substituïu els fitxers de l'aplicació

Instal·leu el contingut de `web/` en un directori nou. Si sobreescriviu l’antic, hi poden quedar fitxers obsolets.

En particular:

- comenceu amb el nou `config.inc.php-sample`;
- transferiu-hi els valors necessaris de l'antic `config.inc.php`;
- torneu a aplicar de manera expressa els temes personalitzats i el contingut de les preguntes freqüents; i
- no substituïu els nous fitxers predeterminats per còpies antigues.

## Actualització de la base de dades

L’esquema estàndard es manté a la versió 82. No torneu a importar els scripts d’instal·lació.

Les actualitzacions d'MRBS adapten automàticament els esquemes antics quan l'aplicació nova s'executa per primera vegada. El procés pot demanar credencials de base de dades amb permisos per modificar taules.

Utilitzeu un compte d'actualització dedicat si el compte d'execució normal no pot canviar l'esquema.

## Verificació

Comproveu el servidor i el camí de l’enllaç de restabliment rebut per correu. Reserveu alhora la mateixa sala i hora en dues sessions. Només s’ha d’acceptar una reserva.

Després de l'actualització, proveu:

- iniciar sessió i tancar sessió;
- accés d'administrador;
- visualitzacions diàries, setmanals i mensuals;
- crear, editar i suprimir;
- reserves recurrents;
- aprovació i registre quan estigui habilitat;
- cerca, informes i exportació;
- lliurament de correu electrònic; i
- sistemes d'autenticació o integració com ara LDAP, SAML o un CMS.

Comproveu a la pàgina **Ajuda** de l'administrador que les versions d'MRBS i de l'esquema siguin les esperades.

## Retrocés

Una recuperació requereix tant els fitxers d'aplicació anteriors com una còpia de seguretat de la base de dades compatible. La restauració només dels fitxers pot deixar l'aplicació antiga connectada a un esquema més nou.
