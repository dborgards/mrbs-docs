# Zone și săli

Zonele și sălile alcătuiesc structura de bază a unei instalări MRBS.

## Planificați ierarhia

Utilizați o zonă pentru resurse care împărtășesc comportamentul de programare. Limitele bune ale zonei includ:

- o clădire sau campus;
- un fus orar;
- un departament cu administratori proprii;
- un orar sau o rezoluție de timp; sau
- o politică comună de rezervare și confidențialitate.

Folosiți săli pentru resursele individuale rezervate de oameni.

## Setări zonă

Administrarea zonei controlează setări precum:

- fus orar;
- programare bazată pe timp sau pe perioadă;
- orele de deschidere și închidere;
- rezoluția intervalului de timp și durata implicită;
- ferestre de rezervare în avans și anulare;
- durata maximă de rezervare și limitele de utilizare;
- confidențialitate;
- aprobare, memento-uri și confirmare;
- înregistrarea; şi
- tip de rezervare implicit.

Setările salvate pentru o zonă existentă sunt stocate în baza de date.

!!! important

    `areadefaults.inc.php` furnizează valori implicite pentru zonele **nou**. Schimbarea acesteia nu actualizează zonele existente. Editați zonele existente prin **Săli**.

## Setări sală

Dați fiecărei săli un nume unic, de recunoscut. Descrierile pot include instrucțiuni privind capacitatea, echipamentul, accesibilitatea sau locația.

Câmpurile de contact ale administratorului pot fi utilizate pentru notificare și management delegat. Păstrați adresele la zi, mai ales când administratorii de zonă sau de sală primesc mesaje de rezervare.

## Modul de perioadă

Modul perioadă înlocuiește orele de ceas cu intervale numite, cum ar fi lecțiile sau turele. Definiți perioadele în configurație înainte de a crea sau de a modifica o zonă care le folosește.

Modificările unui orar live pot afecta modul în care sunt afișate rezervările existente. Planificați și testați modificările semnificative ale perioadei înainte de a le aplica în producție.

## Câmpuri personalizate pentru sală

MRBS poate afișa coloane de baze de date suplimentare pe săli. Câmpurile personalizate necesită o modificare a schemei și o configurare pentru etichete sau opțiuni de selecție.

Mai întâi faceți o copie de rezervă a bazei de date și urmați regulile de câmp personalizat din documentul original [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/INSTALL.md) pentru MRBS 1.14.2.
