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

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Notes de version MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sessions par cookie](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Si `$auth['session_cookie']['secret']` est absent, vide ou égal à l’ancienne
  valeur par défaut, MRBS génère une clé de signature aléatoire et la conserve
  en base. Les utilisateurs doivent se reconnecter.
- `$auth['session_cookie']['include_ip']` prend désormais effet. Par défaut
  (`true`), tout changement d’adresse IP impose une nouvelle connexion. Ne
  choisir `false` que si des changements fréquents perturbent l’accès.

## 1.14.0 → 1.14.1 {#calendar-url}

**Importation d’un calendrier par URL**

Utiliser l’URL HTTP ou HTTPS finale. Le nom d’hôte doit se résoudre uniquement
en adresses IP publiques et le serveur web doit pouvoir joindre l’hôte
directement. MRBS ne suit pas les redirections.

Pour un calendrier sur un intranet ou à une adresse privée, télécharger le
calendrier et l’importer sous forme de fichier.

## 1.13.x → 1.14.0

- Supprimer toute ancienne copie de `checklang.php` du répertoire web. Exécuter
  [`check_language.php`](../admin-guide/text-and-translations.md) sur une copie de
  test. Seuls les administrateurs figurant dans `$auth['check_language_users']` y
  ont accès.
- Avec [`config`](../authentication/index.md), il n’y a plus de comptes d’exemple.
  Définir ses propres comptes dans `$auth['user']` dans le fichier
  `config.inc.php`.
- Par défaut, une authentification [LDAP](../authentication/ldap.md) par mot de
  passe exige LDAPS ou StartTLS. En cas d’échec de StartTLS, la connexion est
  toujours refusée.
- [POP3](../authentication/external.md#pop3) avec USER/PASS exige par défaut une
  connexion chiffrée.
- Par défaut, [SMTP](../admin-guide/email.md) avec authentification exige TLS. Si
  `$smtp_settings['secure']` est vide, STARTTLS est utilisé.

!!! warning

    Laisser ces exceptions désactivées. Les activer risque d’exposer les mots de
    passe sur le réseau.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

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

Installer le contenu de `web/` dans un nouveau répertoire. Écraser l’ancien
risque de laisser des fichiers obsolètes.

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
