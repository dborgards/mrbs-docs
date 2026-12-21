# Recherche et rapports

La recherche aide à trouver des réservations. Les rapports fournissent des
résultats structurés pour une période et peuvent être exportés.

## Recherche

Utilisez-la lorsque vous connaissez une partie du titre, de la description, du
créateur ou d’un autre champ indexé. Les résultats sont paginés ; la taille par
défaut est définie par `$search["count"]`.

Les champs privés et détails de réservation restent soumis au contrôle d’accès.

## Rapports

Un rapport peut être filtré par :

- période ;
- zone ou salle ;
- type de réservation ;
- créateur ;
- description ou autre champ ;
- champ personnalisé ajouté à la base.

Dans MRBS 1.14.0, la période par défaut est de 60 jours.

## Export

Selon le rapport et la configuration, les résultats peuvent être téléchargés
en CSV, feuille de calcul ou autre format pris en charge.

Les entrées du calendrier peuvent aussi être exportées au format iCalendar pour
les clients de calendrier et autres systèmes de planification.

Dans les fichiers CSV, une apostrophe précède les textes commençant par `=`, `+`,
`-`, `@`, `TAB`, `CR`. Les nombres restent inchangés. Vérifier les imports en
aval.

```text
@team  →  '@team
-12    →  -12
```

## Rapports publics

Les administrateurs peuvent exposer certains rapports sans authentification
normale grâce à des clés et listes d’autorisation. Cette fonction est désactivée
par défaut.

!!! warning

    Un rapport public peut révéler des informations de réservation. Limitez les
    zones et salles, employez des clés impossibles à deviner et contrôlez le
    résultat en étant déconnecté avant de publier le lien.
