# Notes de version MRBS 1.14.2

[Mise à niveau](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sessions par cookie](../operations/upgrading.md#cookie-upgrade) · MRBS ignore
  l’ancienne clé de signature connue de tous et lie par défaut chaque session
  par cookie à l’adresse IP du client.
- Chaque session par cookie conserve sa propre date d’expiration. Son
  enregistrement n’ajoute plus de lignes dans `variables`.
- [Multisite](../operations/multisite.md) · Indiquer un seul nom de répertoire
  pour `site`. MRBS renvoie HTTP 403 pour `.`, `..` ou un nom contenant `/`, `\`
  ou un octet nul.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Par
  défaut, MRBS masque les identifiants, mots de passe et clés de
  réinitialisation et de rapport dans les données GET et POST du journal
  d’erreurs.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Importation d’un calendrier par URL](../operations/upgrading.md#calendar-url)
  · Utiliser l’URL HTTP ou HTTPS finale. Le nom d’hôte doit se résoudre
  uniquement en adresses IP publiques et le serveur web doit pouvoir joindre
  l’hôte directement. MRBS ne suit pas les redirections.
- MRBS bloque les redirections vers d’autres sites via des liens de connexion
  manipulés.
- Les administrateurs des utilisateurs ne peuvent pas modifier les comptes de
  niveau supérieur au leur.
- MRBS vérifie le droit de modifier la réservation d’origine avant d’en envoyer
  les détails par courriel. Si la transaction est annulée, MRBS supprime les
  notifications en attente.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages)
  · Les messages d’importation concernant les nouvelles zones, les nouvelles
  salles et le nombre d’événements utilisent désormais MessageFormatter. La
  syntaxe ICU des apostrophes fonctionne aussi sans `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Cette version corrige des failles XSS dans les messages d’importation de
  calendriers et dans la vue d’impression de DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Avec [`config`](../authentication/index.md), il n’y a plus de comptes d’exemple.
  Définir ses propres comptes dans `$auth['user']` dans le fichier
  `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Par défaut, une authentification [LDAP](../authentication/ldap.md) par mot de
  passe exige LDAPS ou StartTLS. En cas d’échec de StartTLS, la connexion est
  toujours refusée.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) avec USER/PASS exige par défaut une
  connexion chiffrée.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Par défaut, [SMTP](../admin-guide/email.md) avec authentification exige TLS. Si
  `$smtp_settings['secure']` est vide, STARTTLS est utilisé.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Supprimer toute ancienne copie de `checklang.php` du répertoire web. Exécuter
  [`check_language.php`](../admin-guide/text-and-translations.md) sur une copie de
  test. Seuls les administrateurs figurant dans `$auth['check_language_users']` y
  ont accès.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Les limites de réservation, les nombres d’inscrits et les réinitialisations de
  mot de passe utilisent désormais MessageFormatter. Dans `$vocab_override`, les
  anciens formats `sprintf` restent compatibles mais déclenchent un avertissement
  de dépréciation avec des valeurs nommées.
- Enregistrer `$db_login` et `$db_password` dans un fichier hors de la racine web.
  L’inclure dans [`config.inc.php`](../admin-guide/config-file.md) avec un chemin
  absolu.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Lors de l’import d’un calendrier, MRBS échappe les noms de fichiers avant de les
  afficher pour empêcher les injections de script (XSS).
  [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Une transaction en base empêche désormais deux demandes simultanées de réserver la
  même salle au même moment.
- Le formulaire vérifie à nouveau la durée maximale lors d’un changement de type de
  réservation. Définir les exceptions séparément pour les horaires et les périodes.
- Le renommage des salles fonctionne à nouveau sous PostgreSQL. Les erreurs de zone
  affichent correctement les caractères spéciaux.
  [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4
- Les messages de durée maximale respectent les pluriels locaux. Les traductions des
  tableaux suivent BCP 47. Les guides d’installation et d’authentification et
  l’historique des versions sont au format Markdown.

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · Le programme externe reçoit le nom d’utilisateur en un seul
  argument.
  [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · Le client vérifie le message d’accueil après reconnexion et refuse les
  sauts de ligne dans les identifiants.
  [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Avec `ext` et `nw`, passer les arguments contenant des espaces sous forme de
  tableau. Les chaînes sont découpées aux espaces blancs, même entre guillemets.
- Supprimer `$clipped`. La vue mensuelle utilise toujours `$clipped_month`.
- Un rappel pour une occurrence met à jour la bonne série et ses réservations. Le
  retour au formulaire après conflit fonctionne même si un champ obligatoire
  configuré manque dans la base.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- Les durées et les réservations en attente utilisent MessageFormatter.
  [Conserver les marqueurs](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)
  permet de choisir le gestionnaire interne de sessions. Le gestionnaire en base
  reste le choix par défaut quand il est disponible.
- La recherche, la pagination et la suppression groupée des rapports fonctionnent à
  nouveau. Le code QR du kiosque utilise le bon chemin. La copie des adresses e-mail
  élimine les doublons.

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Avec `db`, la réinitialisation du mot de passe exige une URL publique complète
  dans `$url_base`, avec protocole, hôte et chemin d’installation. Sinon le lien
  disparaît et toute demande renvoie à la page de connexion.
  [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Dans les fichiers CSV, une apostrophe précède les textes commençant par `=`, `+`,
  `-`, `@`, `TAB`, `CR`. Les nombres restent inchangés. Vérifier les imports en
  aval.
  [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Seuls les administrateurs de réservations peuvent demander des précisions. Les
  utilisateurs ordinaires ne peuvent envoyer de rappel aux administrateurs que pour
  leurs propres réservations.
  [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · Les valeurs des filtres et les noms distinctifs sont échappés séparément
  avec `ldap_escape()`.
  [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` transmet les arguments séparément. Sous Windows, vérifier la version
  minimale de la branche utilisée.
  [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · Les clés de langue inconnues sont échappées avant affichage.
  [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md) permet d’exiger des
  adresses e-mail uniques.
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
  règle la fréquence de mise à jour du profil. Un changement de niveau d’accès
  renouvelle l’identifiant de session.