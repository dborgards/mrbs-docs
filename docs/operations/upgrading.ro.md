# Actualizare

Tratați actualizarea MRBS ca pe o modificare atât a aplicației, cât și a bazei de date.

## Înainte de actualizare

1. Citiți notele de lansare pentru fiecare versiune încrucișată.
2. Faceți o copie de rezervă a bazei de date și verificați dacă poate fi restaurată.
3. Faceți copii de rezervă pentru `config.inc.php`, teme personalizate, fișiere cu întrebări frecvente ale site-ului și alte modificări locale.
4. Înregistrați configurația curentă PHP, baza de date, autentificare și e-mail.
5. Programați o fereastră de întreținere pentru sistemele de producție.

!!! warning

    Nu suprascrieți instalarea și presupuneți că modificările locale vor supraviețui. Comparați configurația dvs. cu noul eșantion și aplicați din nou modificările intenționate.

## 1.13.x → 1.14.0

[Note de lansare pentru MRBS 1.14.0](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.0/UPGRADE.md)

- Ștergeți toate copiile vechi ale fișierului `checklang.php` din directorul web. Rulați [`check_language.php`](../admin-guide/text-and-translations.md) pe o copie de test. Numai administratorii enumerați în `$auth['check_language_users']` au acces.
- Metoda [`config`](../authentication/index.md) nu mai include conturi de exemplu. Definiți utilizatorii proprii în `$auth['user']` din fișierul `config.inc.php`.
- Autentificarea [LDAP](../authentication/ldap.md) cu parolă necesită implicit LDAPS sau StartTLS. Dacă StartTLS eșuează, conexiunea este întotdeauna respinsă.
- [POP3](../authentication/external.md#pop3) cu USER/PASS necesită implicit o conexiune criptată.
- [SMTP](../admin-guide/email.md) cu autentificare necesită implicit TLS. Dacă `$smtp_settings['secure']` este gol, se utilizează STARTTLS.

!!! warning

    Lăsați aceste excepții dezactivate. Activarea lor poate expune parolele în rețea.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Pentru `db`, resetarea parolei necesită în `$url_base` adresa URL publică completă, cu protocol, gazdă și cale. Altfel, linkul este ascuns, iar cererile revin la autentificare.

```php
$url_base = "https://example.org/mrbs";
```

- Pentru `ext` și `nw`, transmiteți argumentele cu spații într-un tablou. Șirurile sunt separate la spații chiar și între ghilimele.
- Exportul CSV adaugă un apostrof înaintea textelor care încep cu `=`, `+`, `-`, `@`, `TAB`, `CR`. Numerele nu se schimbă.
- Eliminați `$clipped`. Vizualizarea lunară folosește în continuare `$clipped_month`.

[Program extern](../authentication/external.md) · [Căutare și rapoarte](../user-guide/search-and-reports.md)

## Înlocuiți fișierele aplicației

Instalați o copie curată a noii ediții. Transferați fișiere specifice site-ului, nu fișiere de aplicații vechi.

În special:

- începe de la noul `config.inc.php-sample`;
- transfera valorile cerute din vechiul `config.inc.php`;
- reaplicați teme personalizate și conținut de întrebări frecvente în mod deliberat; şi
- nu înlocuiți fișierele implicite noi cu copii vechi.

## Actualizarea bazei de date

Schema standard rămâne la versiunea 82. Nu rulați din nou scripturile de instalare.

MRBS actualizează automat schemele istorice acceptate la prima rulare a aplicației. Poate solicita acreditări ale bazei de date cu drepturi de modificare a tabelelor.

Utilizați un cont de upgrade dedicat dacă contul normal de rulare nu poate schimba schema.

## Verificare

Verificați gazda și calea linkului din e-mailul de resetare. Rezervați simultan aceeași sală la aceeași oră în două sesiuni. O singură rezervare trebuie acceptată.

După actualizare, testați:

- autentificare și deconectare;
- acces administrator;
- vizualizări de zi, săptămână și lună;
- creați, editați și ștergeți;
- rezervări recurente;
- aprobarea și înregistrarea acolo unde sunt activate;
- căutare, rapoarte și export;
- livrare prin e-mail; şi
- fundal sau căi de integrare, cum ar fi LDAP, SAML sau autentificare CMS.

Verificați pagina de administrator **Ajutor** pentru versiunile așteptate MRBS și schema.

## Rollback

O derulare înapoi necesită atât fișierele aplicației anterioare, cât și o copie de rezervă compatibilă a bazei de date. Restaurarea numai a fișierelor poate lăsa vechea aplicație conectată la o schemă mai nouă.
