# Réservations récurrentes

Une réservation récurrente crée une série depuis un seul formulaire. Elle
convient aux réunions hebdomadaires, revues mensuelles, périodes de cours et
autres événements réguliers.

## Créer une série

Lorsque la récurrence est disponible :

1. Créez normalement une réservation.
2. Activez l’option de répétition.
3. Choisissez le motif et l’intervalle.
4. Fixez la date de fin.
5. Vérifiez les dates générées et enregistrez.

Les motifs proposés dépendent du mode de calendrier configuré.

## Positions mensuelles

MRBS distingue un jour numéroté du dernier jour correspondant dans le mois.

- **Cinquième lundi** ne crée une occurrence que dans les mois qui en ont cinq.
- **Dernier lundi** utilise le quatrième lorsque le mois n’en a que quatre.

La même distinction s’applique en comptant depuis la fin du mois.

## Conflits et limites

Chaque occurrence est contrôlée. La série peut échouer si :

- une date entre en conflit avec une réservation existante ;
- une occurrence enfreint les règles de la zone ;
- la série dépasse le nombre maximal d’entrées ;
- la date de fin sort de la période de réservation autorisée.

MRBS 1.12.2 limite par défaut la génération à 366 entrées. Les administrateurs
peuvent modifier `$max_rep_entrys`, mais doivent conserver une limite pratique
contre les séries accidentellement trop longues.

## Modifier ou supprimer une série

MRBS distingue une occurrence isolée de toute la série lors d’une modification
ou suppression.

Modifiez une seule occurrence pour une exception, par exemple une réunion
déplacée. Modifiez la série si le calendrier lui-même change.

!!! warning

    Avant de supprimer ou modifier fortement une longue série, vérifiez si
    certaines occurrences ont déjà été adaptées. Une action globale peut
    toucher plus de réservations que prévu.
