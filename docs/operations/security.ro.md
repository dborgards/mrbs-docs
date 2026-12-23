# Securitate

Securitatea depinde de serverul web, PHP, baza de date, configurația MRBS și furnizorul de identitate ales.

## Păstrați software-ul la zi

- **1.14.2** · MRBS ignoră vechea cheie de semnare cunoscută public și asociază implicit sesiunile cu module cookie cu adresa IP a clientului.
- **1.14.1** · MRBS blochează redirecționările către alte site-uri prin linkuri de autentificare modificate.
- **1.14.0** · Această versiune remediază vulnerabilități XSS în mesajele de import al calendarelor și în vizualizarea pentru imprimare din DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Ștergeți toate copiile vechi ale fișierului `checklang.php` din directorul web.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [Note de lansare pentru MRBS 1.14.2](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

Păstrați PHP, baza de date, serverul web și sistemul de operare în ciclurile de viață acceptate ale furnizorului.

## Protejați configurația și comunicațiile

- Serviți MRBS peste HTTPS.
- Restricționați accesul la `config.inc.php`.
- Păstrați baza de date, SMTP, LDAP și acreditările API în afara controlului sursei.
- Verificați TLS colegii și numele de gazdă.
- Rotiți acreditările după o expunere suspectată.

## Privilegii baze de date

Utilizați un cont dedicat bazei de date de rulare. Acordați numai privilegiile necesare aplicației. Utilizați un cont separat de schimbare a schemei pentru upgrade-uri acolo unde este practic din punct de vedere operațional.

Backup-urile conțin date despre rezervări și utilizatori și necesită aceeași protecție ca și baza de date de producție.

## Acces public

Examinați în mod explicit comportamentul deconectat:

- vizibilitatea detaliilor rezervării;
- rezervări private;
- căutări și rapoarte publice;
- modul chioșc;
- exporturi de calendare; şi
- nume de înregistrare.

Utilizați `$auth['deny_public_access']` când toate accesul ar trebui să necesite o sesiune.

## Fișiere de instalare

Nu expuneți utilitarele de testare, scripturile SQL, copiile de rezervă, jurnalele sau copiile de configurare prin serverul web. Fișierele precum `testdata.php` sunt pentru testare și nu trebuie să rămână accesibile publicului.

## Înregistrare

Înregistrați erorile operaționale fără acreditări sau conținut privat de rezervare. Înregistrarea acreditărilor este dezactivată în mod implicit și ar trebui să rămână dezactivată:
{: #credentials }

```php
$auth['log_credentials'] = false;
```

În mod implicit, MRBS maschează numele de utilizator, parolele și cheile de resetare a parolelor și de acces la rapoarte din datele GET și POST în jurnalul de erori.

## Revizuire de rutină

Examinați în mod regulat:

- conturi de administrator;
- contacte cu administratorul de zonă și sală;
- chei de raport public;
- secretele furnizorului de identitate;
- restaurare de rezervă;
- dependență și actualizări de lansare; şi
- jurnalele web și ale aplicațiilor pentru acces neașteptat.
