# Prima configurare

Parcurgeți acești pași înainte de a pune MRBS la dispoziția utilizatorilor obișnuiți.

## Creați primul administrator

Metoda implicită de autentificare este `db`. La o nouă instalare, MRBS vă solicită să creați primul cont de administrator.

Utilizați un cont unic cu o parolă puternică. Creați conturi separate pentru non-administratori pentru rezervările normale în loc să utilizați contul de administrator pentru munca zilnică.

Dacă ați selectat o altă metodă de autentificare, definiți asocierea administratorilor înainte de a continua. Consultați [Autentificare](../authentication/index.md).

## Creați o zonă

O **zonă** grupează camere care au o locație, un orar sau o politică de rezervare. Exemplele includ o clădire, un birou, un campus sau o colecție de echipamente.

1. Conectați-vă ca administrator.
2. Deschideți **Săli**.
3. Adăugați o zonă.
4. Setați fusul orar, orele de deschidere, rezoluția orară și politica de rezervare.
5. Salvați zona.

Setările zonei stocate în baza de date se aplică zonei respective. Modificările aduse `areadefaults.inc.php` sau modificările echivalente afectează numai zonele create ulterior.

## Creați o sală

Fiecare resursă rezervabilă este reprezentată ca o cameră.

1. Deschideți zona din **Camere**.
2. Adăugați o cameră.
3. Dați-i un nume și o descriere clare.
4. Adăugați detalii de contact sau o adresă de administrator dacă este necesar.
5. Salvați sala.

Sălile pot reprezenta mai mult decât săli de întâlnire fizice, de exemplu vehicule, echipamente, birouri sau spații de predare.

## Faceți o rezervare de probă

Deschideți o vizualizare calendar, alegeți un interval orar disponibil și creați o scurtă rezervare de test. Verificați că:

- rezervarea apare în camera și fusul orar așteptat;
- o altă rezervare suprapusă este respinsă;
- creatorul poate edita sau șterge rezervarea;
- un administrator îl poate gestiona; şi
- destinatarii de e-mail configurați primesc un mesaj.

Ștergeți rezervarea de test când verificarea este finalizată.

## Examinați instalarea

În calitate de administrator, deschideți **Ajutor** și confirmați:

- MRBS raportează versiunea 1.12.2;
- sistemul de baze de date așteptat este conectat;
- metodele de autentificare și de sesiune prevăzute sunt active;
- ora serverului și fusul orar al camerei sunt corecte; şi
- sunt încărcate extensiile necesare PHP.

Apoi revizuiți:

- [Securitate](../operations/security.md)
- [Utilizatori și permisiuni](../admin-guide/users-and-permissions.md)
- [Politici de rezervare](../admin-guide/booking-policies.md)
- [Notificări prin e-mail](../admin-guide/email.md)
