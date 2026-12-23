# `config.inc.php` en détail

`web/config.inc.php` est le fichier propre à l’installation. Il contient les
réglages locaux et souvent des secrets. Il appartient à l’environnement
d’exploitation, pas au code applicatif.

## Créer le fichier

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Toujours partir de l’exemple de la même version MRBS.

## Ordre de chargement

MRBS charge successivement les valeurs système, les valeurs des nouvelles
zones, `config.inc.php`, la configuration du site, puis les contrôles internes.
Une affectation ultérieure remplace une valeur précédente.

```mermaid
flowchart LR
  System[Valeurs système] --> Area[Nouvelles zones]
  Area --> Local[config.inc.php]
  Local --> Site[Configuration du site]
  Site --> Check[Validation]
```

Les zones existantes sont configurées dans **Salles** et stockées en base.

## Syntaxe PHP

```php
$timezone = 'Europe/Paris';
$default_view = 'week';
$kiosk_mode_enabled = false;
$search['count'] = 30;
```

Utiliser de vrais booléens, pas des chaînes :

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Incorrect : chaîne non vide
```

Les tableaux peuvent employer l’une ou l’autre syntaxe prise en charge par
PHP :

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Terminer chaque instruction par `;` et ne pas ajouter de balise finale `?>`.

## Réglages minimaux

```php
$timezone = 'Europe/Paris';
$url_base = "https://example.org/mrbs";
$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

Enregistrer `$db_login` et `$db_password` dans un fichier hors de la racine web.
L’inclure dans [`config.inc.php`](../getting-started/installation.md) avec un
chemin absolu.

Pour PostgreSQL, utiliser `$dbsys = 'pgsql';`. Le préfixe doit correspondre au
schéma installé. `127.0.0.1` force une connexion TCP MySQL lorsque `localhost`
sélectionne un socket.

## Configuration de la base

### Choisir la base

Pour MySQL ou MariaDB :

```php
$dbsys = 'mysql';
```

Pour PostgreSQL :

```php
$dbsys = 'pgsql';
```

### Comportement de la connexion

Avec MySQL, `localhost` peut sélectionner un socket Unix. Utiliser `127.0.0.1`
pour forcer TCP. Un port non standard se règle séparément :

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL peut sélectionner un schéma :

```php
$db_schema = 'public';
```

Le préfixe doit correspondre au schéma installé :

```php
$db_tbl_prefix = 'mrbs_';
```

N’activer les connexions persistantes qu’après mesure et examen des
transactions et verrous.

## URL et proxy inverse

Avec `db`, la réinitialisation du mot de passe exige une URL publique complète
dans `$url_base`, avec protocole, hôte et chemin d’installation. Sinon le lien
disparaît et toute demande renvoie à la page de connexion.

MRBS déduit normalement son URL. Derrière un proxy ou un préfixe, reprendre les
réglages URL appropriés de `systemdefaults.inc.php`. Tester ensuite les
redirections, les liens d’e-mail, iCalendar, le kiosque, le multisite et HTTPS.

[Réinitialisation du mot de passe](../authentication/database.md)

## Authentification et sessions

```php
$auth['type'] = 'db';
$auth['session'] = 'php';
$auth['deny_public_access'] = true;
$auth['admin_must_obey_policies'] = true;
```

Ne pas conserver les utilisateurs d’exemple. Tester séparément utilisateur,
administrateur et visiteur déconnecté. Voir
[Authentification](../authentication/index.md).

Un système externe exige ses propres réglages, par exemple :

```php
$auth['type'] = 'ldap';
$auth['session'] = 'php';
```

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

Par défaut, la première requête après 24 heures actualise le profil. Un intervalle
de 0 désactive ce contrôle. Avec le gestionnaire interne de PHP, MRBS ne chiffre
pas les sessions.

### Sessions par cookie {#session-cookie}

`$auth['session'] = 'cookie'`

Si `$auth['session_cookie']['secret']` est absent, vide ou égal à l’ancienne
valeur par défaut, MRBS génère une clé de signature aléatoire et la conserve en
base. Les utilisateurs doivent se reconnecter.

`$auth['session_cookie']['include_ip']` prend désormais effet. Par défaut
(`true`), tout changement d’adresse IP impose une nouvelle connexion. Ne choisir
`false` que si des changements fréquents perturbent l’accès.

## Contrôle d’accès

Examiner ensemble accès public, rapports publics, kiosque et confidentialité :

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

## Calendrier et interface

```php
$default_view = 'week';
$weekstarts = 1;
$display_mincals = true;
```

Les formats date/heure dépendent de la locale. Copier l’entrée complète de
`$datetime_formats` lors d’une adaptation.

## Règles de réservation

Les règles de zone existantes se gèrent dans l’interface. Regrouper les limites
globales et expliquer leur raison :

```php
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

## E-mail

```php
$mail_settings['admin_backend'] = 'smtp';
$mail_settings['from'] = 'mrbs@example.org';
$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['secure'] = 'tls';
```

Conserver la vérification des certificats et protéger les identifiants. Voir
[Notifications par e-mail](email.md).

## Langue et textes locaux

```php
$default_language_tokens = 'fr';
```

Personnaliser les libellés sans modifier `web/lang/lang.*` :

```php
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
```

Les substitutions `$vocab_override` évitent de modifier les fichiers `lang.*`.
Voir [Textes et traductions](text-and-translations.md).

## Champs personnalisés

Les colonnes personnalisées peuvent recevoir un libellé et des options dans la
configuration :

```php
$vocab_override['fr']['room.coffee_machine'] = 'Machine à café';
$select_options['entry.catering'] = array(
    'c' => 'Café',
    's' => 'Sandwichs'
);
$is_mandatory_field['entry.catering'] = true;
```

Créer d’abord les colonnes. Une colonne ajoutée à `entry` doit être ajoutée à
l’identique à `repeat`.

Voir [Champs personnalisés](custom-fields.md) pour types, schéma, validation et
confidentialité.

## Inclure les secrets

Un fichier de secrets doit être hors de la racine web et chargé par chemin
absolu :

```php
require '/etc/mrbs/database-secrets.php';
```

Le fichier doit rester hors de la racine web. Les variables d’environnement
peuvent aussi être lues explicitement :

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Vérifier qu’une variable d’environnement obligatoire n’est pas vide.

## Multisite

En multisite, chaque site doit avoir au minimum un préfixe de tables distinct :

```php
$multisite = true;
$db_tbl_prefix = 'paris_';
```

Authentification, courrier et thème peuvent varier. Voir
[Multisite](../operations/multisite.md).

## Débogage

N’activer le débogage que temporairement et garder :

```php
$auth['log_credentials'] = false;
```

## Maintenance lors des mises à niveau

Pour une mise à niveau, partir du nouvel exemple, comparer les anciens
ajustements et ne transférer que les valeurs nécessaires.

## Liste de validation

```console
php -l /var/www/mrbs/config.inc.php
```

Tester ensuite base, fuseaux, connexion, droits, réservations, e-mail, rapports,
exports, kiosque et multisite. Les journaux ne doivent contenir ni mots de passe
ni données privées.

## Organisation recommandée

Garder le fichier court et regrouper les réglages :

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Fuseau horaire
$timezone = 'Europe/Paris';
$url_base = "https://example.org/mrbs";

// Base de données
$dbsys = 'mysql';

// Authentification
$auth['type'] = 'db';
$auth['session'] = 'php';
```

Commenter la raison des valeurs non évidentes.
