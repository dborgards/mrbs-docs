# Multisite

Le mode multisite permet à une seule installation du code MRBS de servir
plusieurs sites logiquement distincts.

```php
$multisite = true;
```

Chaque site possède un répertoire :

```text
sites/
└── example/
    └── config.inc.php
```

Sélection par chaîne de requête :

```text
https://rooms.example.org/?site=example
```

Indiquer un seul nom de répertoire pour `site`. MRBS renvoie HTTP 403 pour `.`,
`..` ou un nom contenant `/`, `\` ou un octet nul.

## Modèle d’isolation

Chaque site doit au minimum avoir son propre préfixe :

```php
$db_tbl_prefix = 'example_';
```

Sa configuration peut aussi remplacer thème, authentification, courrier et
autres réglages.

!!! warning

    Multisite partage le code et ne fournit pas une forte isolation entre
    locataires. Une erreur ou vulnérabilité peut toucher plusieurs sites.
    Employer des déploiements séparés si une isolation plus forte est requise.

## Exploitation

- Sauvegarder les tables et la configuration de chaque site.
- Mettre tous les sites à niveau ensemble.
- Tester l’authentification séparément.
- Vérifier que les liens conservent la sélection du site.
- Contrôler kiosque et rapports publics dans chaque contexte.
- Documenter les préfixes contre une maintenance croisée accidentelle.

L’intégration MRBS 1.14.2 ne prend pas en charge l’authentification WordPress
multisite.

[Réinitialisation du mot de passe](../authentication/database.md) · `$url_base` →
`reset_password.php?…&site=example`
