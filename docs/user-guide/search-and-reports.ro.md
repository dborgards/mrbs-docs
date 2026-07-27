# Căutare și rapoarte

Căutarea îi ajută pe utilizatori să găsească rezervări, iar rapoartele oferă rezultate structurate pentru un interval de date, care pot fi exportate.

## Caută

Utilizați căutarea atunci când cunoașteți o parte a titlului unei rezervări, a descrierii, a creatorului sau a altui câmp indexat. Rezultatele sunt paginate; dimensiunea implicită a paginii este controlată de `$search["count"]`.

Câmpurile private și detaliile rezervării rămân supuse controlului accesului.

## Rapoarte

Rapoartele pot fi filtrate după:

- interval de date;
- zona sau camera;
- tip de rezervare;
- creator;
- descriere sau alte câmpuri de rezervare; şi
- câmpuri personalizate adăugate la baza de date.

Perioada implicită de raportare este de 60 de zile în MRBS 1.12.2.

## Exportați

În funcție de raport și de configurația instalării, rezultatele pot fi descărcate ca CSV, foaie de calcul sau alte formate acceptate.

Înregistrările din calendar pot fi exportate și ca date iCalendar. Acesta este destinat schimbului cu clienții de calendar și alte sisteme de planificare.

## Rapoarte publice

Administratorii pot expune rapoartele selectate fără autentificare normală folosind cheile de raport și listele de permise. Aceasta este dezactivată implicit.

!!! warning

    Accesul la raportul public poate dezvălui informații despre rezervare. Restricționați zonele și camerele permise, folosiți chei de neghicit și verificați rezultatul în timp ce sunteți deconectat înainte de a publica un link.
