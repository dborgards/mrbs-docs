# Mise à niveau

Planifier une mise à niveau MRBS comme un changement d’application et de base.

## Avant

1. Lire les notes de chaque version traversée.
2. Sauvegarder la base et vérifier sa restauration.
3. Sauvegarder `config.inc.php`, thèmes, FAQ et modifications locales.
4. Noter les configurations PHP, base, authentification et courrier.
5. Prévoir une fenêtre de maintenance en production.

!!! warning

    Ne pas écraser l’installation en supposant que les changements locaux
    survivront. Comparer la configuration au nouvel exemple et réappliquer les
    substitutions voulues.

## 1.12.x → 1.13.3

[Notes de version MRBS 1.13.3](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

Avec `db`, la réinitialisation du mot de passe exige une URL publique complète
dans `$url_base`, avec protocole, hôte et chemin d’installation. Sinon le lien
disparaît et toute demande renvoie à la page de connexion.

```php
$url_base = "https://example.org/mrbs";
```

- Avec `ext` et `nw`, passer les arguments contenant des espaces sous forme de
  tableau. Les chaînes sont découpées aux espaces blancs, même entre guillemets.
- Dans les fichiers CSV, une apostrophe précède les textes commençant par `=`, `+`,
  `-`, `@`, `TAB`, `CR`. Les nombres restent inchangés. Vérifier les imports en
  aval.
- Supprimer `$clipped`. La vue mensuelle utilise toujours `$clipped_month`.

[Programme externe](../authentication/external.md) · [Recherche et rapports](../user-guide/search-and-reports.md)

## Remplacer les fichiers

Installer une copie propre de la nouvelle version. Reporter les fichiers
propres au site, pas les anciens fichiers applicatifs.

En particulier :

- partir du nouveau `config.inc.php-sample` ;
- transférer les valeurs nécessaires de l’ancien `config.inc.php` ;
- réappliquer volontairement thèmes et FAQ ;
- ne pas remplacer les nouveaux fichiers de valeurs par d’anciennes copies.

## Mise à niveau de la base

Le schéma standard reste à la version 82. Ne pas réimporter les scripts
d’installation dans une base existante.

MRBS met automatiquement à niveau les anciens schémas pris en charge au premier
démarrage. Il peut demander un compte autorisé à modifier les tables.

Utiliser un compte de mise à niveau si le compte d’exécution ne peut modifier
le schéma.

## Vérification

Vérifier l’hôte et le chemin du lien de réinitialisation reçu par e-mail. Réserver
simultanément la même salle au même horaire dans deux sessions. Une seule
réservation doit réussir.

Après un déplacement, vérifier les deux salles. Pour une réservation trop longue,
passer d’un type exempté à un type restreint et vérifier que l’avertissement de
durée réapparaît.

Tester ensuite :

- connexion et déconnexion ;
- accès administrateur ;
- vues jour, semaine et mois ;
- création, modification et suppression ;
- récurrences ;
- approbation et inscription ;
- recherche, rapports et exports ;
- livraison des e-mails ;
- LDAP, SAML ou connexion CMS.

Vérifier sur **Aide** les versions MRBS et de schéma attendues.

## Retour arrière

Il exige les anciens fichiers et une sauvegarde compatible de la base. Restaurer
seulement les fichiers peut relier l’ancienne application à un schéma plus
récent.
