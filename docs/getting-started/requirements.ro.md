# Cerințe

MRBS 1.13.3 este o aplicație PHP care folosește MySQL, MariaDB sau PostgreSQL. Pregătiți serverul web și baza de date înainte de instalarea fișierelor.

## Platformă acceptată

| Componentă | Minimum | Recomandat |
| --- | --- | --- |
| PHP | 7.2.5 | O versiune PHP acceptată în prezent |
| MySQL | 5.5.3 | 5.7.5 sau mai târziu |
| MariaDB | Versiunea compatibilă MySQL | 10.0.2 sau o versiune ulterioară |
| PostgreSQL | 8.2 | O versiune PostgreSQL acceptată în prezent |
| Browser | Browser modern | JavaScript este activat |

MRBS poate rula pe orice server web acceptat de PHP. Apache, nginx cu PHP-FPM și IIS sunt alegeri comune.

!!! note „Scopul versiunii”

    Acestea sunt cerințele publicate cu MRBS 1.13.3. Sistemul dvs. de operare și furnizorul bazei de date pot impune versiuni mai noi acceptate.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/AUTHENTICATION.md)

## Extensii PHP

Instalați extensia pentru baza de date pe care intenționați să o utilizați, împreună cu extensiile necesare și recomandate de mai jos.

| Extensie | Stare | Scop |
| --- | --- | --- |
| `iconv` | Necesar | Conversia setului de caractere și internaționalizare |
| `pdo_mysql` | Necesar pentru MySQL/MariaDB | Conexiune la baza de date |
| `pdo_pgsql` | Necesar pentru PostgreSQL | Conexiune la baza de date |
| `intl` | Recomandat | Formatarea și colaţionarea în funcție de localitate |
| `mbstring` | Recomandat | Manevrarea șirurilor multiocteți |

Alte funcții pot necesita extensii suplimentare. LDAP necesități de autentificare `ldap`; Autentificarea IMAP necesită `imap`; iar unele integrări au propriile lor cerințe.

Verificați instalarea activă în linia de comandă PHP cu:

```console
php --version
php --modules
```

Serverul web poate utiliza o altă instalare PHP. După configurare, un administrator poate deschide **Ajutor** în MRBS pentru a vedea versiunea PHP și extensiile încărcate utilizate de aplicația web.

## Acces la baza de date

Creați:

- o bază de date goală pentru MRBS;
- un cont de bază de date MRBS poate fi utilizat în timpul execuției; şi
- acreditări cu drepturi de schimbare a schemei pentru instalare și upgrade.

Contul de upgrade poate fi separat de contul de rulare cu privilegii mai mici. Faceți întotdeauna o copie de rezervă a bazei de date înainte de o actualizare.

## Înainte de a continua

Ar trebui să știi:

- fusul orar al sălilor rezervate;
- dacă veți folosi MySQL/MariaDB sau PostgreSQL;
- gazda bazei de date, numele, numele de utilizator și parola;
- adresa URL publică la care va fi difuzat MRBS; şi
- pe care [metoda de autentificare](../authentication/index.md) intenționați să-l utilizați.

Continuați cu [Instalare](installation.md).
