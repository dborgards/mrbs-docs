# Choisir une méthode d’authentification

MRBS sépare :

1. la **méthode de session**, qui obtient et conserve l’identité ;
2. la **méthode d’authentification**, qui vérifie l’utilisateur.

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Sessions par cookie](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Niveaux d’accès

MRBS distingue visiteurs inconnus, utilisateurs authentifiés et
administrateurs. L’authentification établit l’identité ; le backend ou la
configuration fixe le niveau.

## Méthodes disponibles dans 1.14.2

| Méthode | Cas d’utilisation |
| --- | --- |
| `db` | MRBS gère ses propres utilisateurs |
| `db_ext` | Les utilisateurs résident dans une autre base SQL |
| `ldap` | LDAP ou Active Directory est disponible |
| `imap`, `imap_php`, `pop3` | Un serveur de courrier vérifie les identifiants |
| `cas`, `saml` | L’organisation dispose d’une authentification unique |
| `joomla`, `wordpress`, `wix` | Une identité de site existante est réutilisée |
| `config` | Une très petite liste locale suffit |
| `ext` | Un programme externe fiable effectue la vérification |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Aucune vérification n’est volontairement requise |

Avec `config`, il n’y a plus de comptes d’exemple. Définir ses propres comptes
dans `$auth['user']` dans le fichier `config.inc.php`.

[POP3](external.md#pop3) avec USER/PASS exige par défaut une connexion chiffrée.

!!! warning

    Ne pas choisir une méthode uniquement parce qu’elle est facile. Examiner
    propriété des mots de passe, cycle des comptes, sécurité du transport,
    administrateurs et récupération.

## Guide de décision

Pour une installation autonome, commencer par
l’[authentification par base de données](database.md). Pour un annuaire géré,
utiliser [LDAP](ldap.md), et pour un SSO établi les
[fournisseurs externes](external.md). Éviter `config` à grande échelle et
réserver `none` aux accès volontairement ouverts.

## Tester avant le déploiement

Tester les connexions réussies et refusées, la déconnexion, l’expiration, les
comptes désactivés, les administrateurs et l’indisponibilité du fournisseur.
Documenter un accès de récupération contre un verrouillage global.
