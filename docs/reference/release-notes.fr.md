# Notes de version MRBS 1.12.2

MRBS 1.12.2 est sorti le 26 mai 2026. Ce manuel vise cette version.

## Sécurité

La version comprend :

- la prévention des redirections ouvertes ;
- des corrections sur plusieurs chemins ;
- une correction du kiosque suivie sous CVE-2026-46688 ;
- une correction de requête serveur forgée à l’import, CVE-2026-46382.

## Compatibilité et maintenance

Changements notables :

- compatibilité PHP 8.5 ;
- meilleure détection des pilotes PDO absents ;
- recommandations pour `intl` et `mbstring` ;
- mises à jour de PHPMailer ;
- amélioration des langues et locales ;
- mise à jour des données d’URL de fuseau.

## Améliorations fonctionnelles

La version ajoute ou améliore :

- les composants iCalendar ;
- l’import/export des champs personnalisés ;
- leurs valeurs par défaut pour les nouvelles entrées ;
- le tri des utilisateurs sans tenir compte de la casse ;
- les règles de réservation pour administrateurs ;
- le kiosque dans les installations multisites.

L’historique complet figure dans `NEWS` de MRBS 1.12.2.

!!! note

    Ces notes ne remplacent ni la
    [procédure de mise à niveau](../operations/upgrading.md), ni la revue de la
    configuration locale.
