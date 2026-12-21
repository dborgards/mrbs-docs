# Fournisseurs d’identité externes

MRBS 1.14.0 s’intègre à plusieurs systèmes d’identité. Préférer celui que
l’organisation exploite et prend déjà en charge.

## CAS

Configurer hôte, port, contexte et chemin d’un certificat CA fiable :

```php
$auth["type"] = "cas";
$auth["session"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Conserver la validation du serveur en production.

## SAML

SAML utilise une installation SimpleSAMLphp existante. Configurer chemin
absolu, source d’authentification et attributs :

```php
$auth["type"] = "saml";
$auth["session"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Associer une identité immuable et unique au nom MRBS. Tester aussi l’absence et
la modification d’attributs.

## WordPress et Joomla

Ces méthodes chargent le CMS environnant et réutilisent comptes et rôles.
Configurer le chemin relatif et associer explicitement rôles utilisateur et
administrateur.

Une mise à niveau du CMS peut affecter l’intégration. Tester ensuite la
connexion MRBS.

`$auth["session"] = $auth["type"];` (`wordpress`, `joomla`)

## Wix

L’intégration Wix utilise une clé API de site et des informations de badge ou
profil. Garder les identifiants hors du dépôt et limiter les autorisations.

## Base externe

`db_ext` lit une base SQL séparée. Utiliser si possible un compte dédié en
lecture seule et sélectionner le bon format de mot de passe.

## Programme externe

La méthode `ext` délègue à un exécutable. Considérer programme et arguments
comme sensibles, éviter l’interpolation shell, restreindre les droits et ne
jamais journaliser les mots de passe.

Avec `ext` et `nw`, passer les arguments contenant des espaces sous forme de
tableau. Les chaînes sont découpées aux espaces blancs, même entre guillemets.

Les chemins sont des exemples. Indiquer le chemin absolu et les arguments du
programme utilisé. Un code de sortie nul indique un succès. Pour NetWare,
l’application ajoute le nom d’utilisateur et transmet le mot de passe sur l’entrée
standard.

**`ext`**

```php
$auth['type'] = 'ext';
$auth['prog'] = '/usr/local/bin/check-user';
$auth['params'] = ['/etc/room service/users', '#USERNAME#', '#PASSWORD#'];
```

**`nw`** · `-S … -U username` · STDIN (`password`)

```php
$auth['type'] = 'nw';
$auth['prog'] = '/usr/local/bin/check-netware';
$auth['params'] = ['Server A'];
```

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/AUTHENTICATION.md)

## POP3

POP3 avec USER/PASS exige par défaut une connexion chiffrée.

```php
$auth['type'] = 'pop3';
$pop3_host = 'ssl://pop3.example.org';
$pop3_port = 995;
$pop3_allow_insecure_auth = false;
```

## Liste de déploiement

- Vérifier TLS du fournisseur.
- Associer explicitement les administrateurs.
- Tester déconnexion et expiration.
- Tester comptes désactivés et supprimés.
- Définir le comportement lors d’une panne.
- Prévoir une récupération après erreur de configuration.
