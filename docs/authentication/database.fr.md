# Authentification par base de données

La méthode `db` stocke utilisateurs, empreintes de mots de passe, champs de
profil et niveaux d’accès dans la base MRBS.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

## Premier administrateur

Sur une installation vide, MRBS demande le premier compte administrateur. Les
administrateurs gèrent ensuite les utilisateurs par l’interface web.

## Administration des utilisateurs

Cette méthode permet :

- création et suppression des utilisateurs ;
- niveaux administrateur ;
- changement et réinitialisation des mots de passe ;
- champs de profil comme nom affiché et e-mail ;
- protection de champs contre la modification par l’utilisateur.

Champs protégés par défaut :

```php
$auth['db']['protected_fields'] = array(
    'level',
    'name',
    'display_name'
);
```

Cette option impose des adresses e-mail uniques. Vérifier les doublons avant de
l’activer.

```php
$auth['db']['unique_email'] = true;
```

Cette option est désactivée par défaut. La comparaison ignore la casse. Pour
Gmail, elle ignore les points avant le @ et considère gmail.com et googlemail.com
comme équivalents. La réinitialisation interdit de reprendre le mot de passe d’un
autre compte ayant la même adresse.

## Réinitialisation du mot de passe

Avec `db`, la réinitialisation du mot de passe exige une URL publique complète
dans `$url_base`, avec protocole, hôte et chemin d’installation. Sinon le lien
disparaît et toute demande renvoie à la page de connexion.

```php
$url_base = "https://example.org/mrbs";
```

Elle exige une adresse valide et un courrier sortant correctement configuré.
La clé a une durée limitée :

```php
$auth['db']['reset_key_expiry'] = 60 * 60 * 24;
```

Tester tout le processus avant d’en dépendre pour récupérer un compte.

Vérifier que le lien reçu par e-mail mène au site public, même derrière un proxy.
Ne pas recopier d’en-tête de requête dans la configuration. Tester le lien après
déconnexion.

## Suppression d’un utilisateur

MRBS peut empêcher la suppression d’un utilisateur référencé par des
réservations :

```php
$auth['db']['prevent_deletion_of_users_in_bookings'] = true;
```

Cela préserve attribution et rapports. Décider selon les règles de conservation
et confidentialité s’il faut garder le compte ou supprimer les données
personnelles.

## Conseils d’exploitation

- Attribuer un compte individuel à chaque personne.
- Ne pas partager les identifiants administrateur.
- Protéger le courrier de réinitialisation.
- Examiner régulièrement les comptes administrateur.
- Sauvegarder la base, qui contient tout le référentiel d’identités.
