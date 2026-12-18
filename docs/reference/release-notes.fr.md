# Notes de version MRBS 1.13.3

[Mise à niveau](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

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