# Requisits

MRBS 1.12.2 és una aplicació PHP recolzada per MySQL, MariaDB o PostgreSQL. Prepareu el servidor d'aplicacions i la base de dades abans d'instal·lar els fitxers.

## Plataforma compatible

| Component | Mínim | Recomanat |
| --- | --- | --- |
| PHP | 7.2.5 | Una versió de PHP compatible actualment |
| MySQL | 5.5.3 | 5.7.5 o posterior |
| MariaDB | Versió MySQL compatible | 10.0.2 o posterior |
| PostgreSQL | 8.2 | Una versió de PostgreSQL compatible actualment |
| Navegador | Navegador modern | JavaScript habilitat |

MRBS es pot executar sota qualsevol servidor web compatible amb PHP. Apache, nginx amb PHP-FPM i IIS són opcions habituals.

!!! note "Àmbit de la versió"

    Aquests són els requisits publicats amb MRBS 1.12.2. El vostre sistema operatiu i el vostre proveïdor de bases de dades poden imposar versions compatibles més noves.

## Extensions PHP

Instal·leu l'extensió per a la base de dades que voleu utilitzar, juntament amb les extensions requerides i recomanades a continuació.

| Extensió | Estat | Propòsit |
| --- | --- | --- |
| `iconv` | Obligatori | Conversió de conjunts de personatges i internacionalització |
| `pdo_mysql` | Necessari per a MySQL/MariaDB | Connexió a la base de dades |
| `pdo_pgsql` | Necessari per a PostgreSQL | Connexió a la base de dades |
| `intl` | Recomanat | Formatatge i intercalació conscients de la configuració regional |
| `mbstring` | Recomanat | Gestió de cadenes multibyte |

Altres funcions poden requerir extensions addicionals. Necessitats d'autenticació LDAP `ldap`; Necessitats d'autenticació IMAP `imap`; i algunes integracions tenen els seus propis requisits.

Comproveu la instal·lació activa de PHP de línia d'ordres amb:

```console
php --version
php --modules
```

El servidor web pot utilitzar una instal·lació PHP diferent. Després de la configuració, un administrador pot obrir **Ajuda** a MRBS per veure la versió de PHP i les extensions carregades utilitzades per l'aplicació web.

## Accés a la base de dades

Crear:

- una base de dades buida per a MRBS;
- un compte de base de dades que MRBS pot utilitzar en temps d'execució; i
- credencials amb drets de canvi d'esquema per a la instal·lació i les actualitzacions.

El compte d'actualització pot ser independent del compte de temps d'execució amb privilegis més baixos. Feu sempre una còpia de seguretat de la base de dades abans d'una actualització.

## Abans de continuar

Has de saber:

- la zona horària de les habitacions que s'estan reservant;
- si utilitzareu MySQL/MariaDB o PostgreSQL;
- l'amfitrió de la base de dades, el nom, el nom d'usuari i la contrasenya;
- l'URL públic en què es publicarà l'MRBS; i
- que [mètode d'autenticació](../authentication/index.md) teniu intenció d'utilitzar.

Continuar amb [Instal·lació](installation.md).
