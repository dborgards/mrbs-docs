# Dépannage

Partir du symptôme et vérifier la couche concernée sans exposer d’identifiants.

## Page vide ou erreur serveur

Consulter les journaux du serveur web et de PHP, vérifier la version, les
extensions, les droits de fichiers et la syntaxe :

```console
php -l config.inc.php
```

## Échec de la base de données

Vérifier `$dbsys`, l’hôte, le port, le nom, l’utilisateur, le mot de passe et le
préfixe. Confirmer que le bon pilote PDO est chargé et que le serveur est
joignable.

## Échec de connexion

Vérifier `$auth["session"]`, `$auth["type"]`, TLS, les filtres, groupes, rôles,
attributs et extensions PHP. Documenter un accès de secours pour les
administrateurs.

### [Sessions par cookie](../admin-guide/config-file.md#session-cookie)

`$auth['session_cookie']['include_ip']` prend désormais effet. Par défaut
(`true`), tout changement d’adresse IP impose une nouvelle connexion. Ne choisir
`false` que si des changements fréquents perturbent l’accès.

### [Réinitialisation du mot de passe](../authentication/database.md)

Avec `db`, la réinitialisation du mot de passe exige une URL publique complète
dans `$url_base`, avec protocole, hôte et chemin d’installation. Sinon le lien
disparaît et toute demande renvoie à la page de connexion.

```php
$url_base = "https://example.org/mrbs";
```

## Importation d’un calendrier par URL

Utiliser l’URL HTTP ou HTTPS finale. Le nom d’hôte doit se résoudre uniquement
en adresses IP publiques et le serveur web doit pouvoir joindre l’hôte
directement. MRBS ne suit pas les redirections.

Pour un calendrier sur un intranet ou à une adresse privée, télécharger le
calendrier et l’importer sous forme de fichier.

## Heures incorrectes

Contrôler les fuseaux de la salle, de la zone et de l’installation, ainsi que
les transitions heure d’été/hiver. Le fuseau des salles est la référence.

## E-mail absent

Vérifier événement et rôle destinataire, puis expéditeur, backend, SMTP,
authentification, TLS et journaux du serveur. Tester séparément création,
modification et suppression.

## Modification sans effet

Causes fréquentes : mauvais fichier, valeurs d’une nouvelle zone au lieu de la
zone existante, mauvaise instance multisite, cache PHP ou affectation
ultérieure.

## Recueillir les diagnostics

Noter versions MRBS et PHP, type de base, extensions utiles, erreur exacte, page
et reproduction minimale. Retirer identifiants, sessions, e-mails et données
privées.
