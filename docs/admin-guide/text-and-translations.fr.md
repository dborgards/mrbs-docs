# Textes et traductions

MRBS sépare le vocabulaire de l’interface, les formulations propres au site,
les pages d’aide et ce manuel MkDocs. Choisir le bon niveau simplifie les mises
à niveau.

| Tâche | Emplacement correct |
| --- | --- |
| Renommer un libellé pour ce site | `$vocab_override` dans `config.inc.php` |
| Ajouter ou améliorer une langue de l’interface MRBS | `web/lang/lang.<langue>` |
| Traduire ou adapter l’aide dans l’application | `web/site_faq/site_faq_<langue>.html` |
| Traduire ce manuel | Fichier avec suffixe de langue sous `docs/` |

## Remplacer le texte d’un site

Ne pas modifier un fichier de langue livré uniquement pour renommer « Salle »
ou le titre du site. Rechercher la clé dans `web/lang/lang.en`, puis la
remplacer :

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

L’ordre est toujours langue puis clé : `$vocab_override[LANG][TOKEN]`.

Exemples de clés propres au site :

```php
$vocab_override['fr']['room.coffee_machine'] = 'Machine à café';
$vocab_override['fr']['entry.catering'] = 'Restauration';
$vocab_override['fr']['entry.description.placeholder'] =
    'Ajoutez les informations destinées à l’équipe';
$vocab_override['fr']['users.zip_code.oninvalid'] =
    'Saisissez un code postal valide';
$vocab_override['fr']['type.C'] = 'Réservation client';
```

Voir [Champs personnalisés](custom-fields.md). Les descriptions des types de
réservation utilisent `type.X`, `X` étant le code configuré.

Ces substitutions survivent aux mises à niveau car elles restent dans la
configuration locale. Vérifier toutefois leur sens si une version modifie le
contexte de la clé originale.

## Conserver les marqueurs

Les textes peuvent contenir des marqueurs `printf` comme `%s`, `%d` ou une
forme positionnelle telle que `%1$d`. Conserver chaque marqueur et son type.
L’ordre des arguments ne peut changer qu’avec les formes positionnelles.

Conserver aussi les fragments HTML voulus, la ponctuation significative et les
espaces intentionnels. Tester les textes avec zéro, une et plusieurs valeurs.

Utiliser MessageFormatter pour les pluriels et inclure `other` dans chaque modèle.
Sans `intl`, seuls `one` pour 1 et `other` sont disponibles.

Les limites de réservation, les nombres d’inscrits et les réinitialisations de mot
de passe utilisent désormais MessageFormatter. Dans `$vocab_override`, les anciens
formats `sprintf` restent compatibles mais déclenchent un avertissement de
dépréciation avec des valeurs nommées.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

Les messages d’importation concernant les nouvelles zones, les nouvelles salles
et le nombre d’événements utilisent désormais MessageFormatter. La syntaxe ICU
des apostrophes fonctionne aussi sans `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Choisir la langue d’exécution

Par défaut, MRBS utilise la langue du navigateur :

```php
$disable_automatic_language_changing = false;
```

Pour imposer une langue :

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'fr';
```

La valeur doit correspondre à un fichier `web/lang/lang.*`.
En sélection automatique, le paramètre régional est prioritaire sur les
préférences du navigateur. Une langue imposée prime sur les deux.

```php
$override_locale = 'fr-FR';
$cli_language = 'fr';
```

Le système d’exploitation du serveur doit prendre la locale en charge.
`$cli_language` concerne les commandes sans navigateur. Pour diagnostiquer,
`$language_debug = true` écrit les informations de langue et de locale dans le
journal d’erreurs ; le désactiver ensuite.

## Ajouter ou maintenir une langue

L’anglais est la référence et la langue de repli. Pour le code détecté `xx` :

```console
cp web/lang/lang.en web/lang/lang.xx
```

Ensuite :

1. Conserver la ligne d’ouverture PHP et toutes les clés `$vocab`.
2. Traduire les valeurs, jamais les noms des clés.
3. Enregistrer en UTF-8.
4. N’utiliser aucune entité HTML sauf `&nbsp;` ; saisir directement les caractères UTF-8.
5. Conserver marqueurs de substitution et balisage intentionnel.
6. Valider la syntaxe PHP.

```console
php -l web/lang/lang.xx
```

Si un texte manque, MRBS consulte la langue par défaut avant l’anglais. Une
substitution locale est prioritaire.

`$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Vérifier l’exhaustivité

Supprimer toute ancienne copie de `checklang.php` du répertoire web.

Exécuter `check_language.php` sur une copie de test. Seuls les administrateurs
figurant dans `$auth['check_language_users']` y ont accès.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Choisir la langue et simuler la mise à jour des fichiers. Vérifier les clés en
double avant d’enregistrer les modifications. La mise à jour conserve l’original
sous le nom `lang.xx.old`.

## Traduire l’aide dans l’application

L’aide ne provient pas de `$vocab`, mais de fichiers séparés :

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Choisir le suffixe sans trait de soulignement :

```php
$faqfilelang = 'fr';
```

Les anciennes valeurs telles que `'_fr'` restent acceptées mais sont
obsolètes. Ce réglage est indépendant de la langue du navigateur. Documenter
les modifications locales des fichiers FAQ et les fusionner lors des mises à
niveau.

## Traduire ce manuel

Le site documentaire utilise des suffixes :

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

L’anglais est la langue de repli de la documentation. Ces fichiers ne modifient
ni l’interface MRBS ni sa page d’aide.

## Processus résistant aux mises à niveau

1. Placer les textes propres au site dans `$vocab_override`.
2. Inventorier les fichiers de langue et de FAQ maintenus localement.
3. Comparer ancien et nouveau `lang.en` pour repérer les clés ajoutées ou modifiées.
4. Exécuter `php -l` sur chaque fichier de langue changé.
5. Exécuter `check_language.php` sur une instance de développement protégée.
6. Examiner séparément les changements de FAQ.
7. Tester toutes les langues actives avant le déploiement.

## Liste de vérification

- Détection du navigateur et langue imposée choisissent la valeur attendue.
- Les clés absentes reviennent à un anglais compréhensible.
- Navigation, formulaires, erreurs, validations et administration s’affichent correctement.
- `%s`, `%d` et marqueurs positionnels reçoivent les bonnes valeurs.
- Dates, heures, jours et fuseaux utilisent la locale voulue.
- E-mails, rapports, exports et commandes utilisent la langue attendue.
- Champs personnalisés, types, indicateurs et erreurs de validation sont traduits.
- L’aide utilise le fichier `site_faq` attendu.
- Les journaux ne gardent ni débogage linguistique ni données sensibles.
