# Aree e stanze

Aree e stanze sono il cuore di un'installazione MRBS.

## Pianifica la gerarchia

Utilizza un'area per le risorse che condividono il comportamento di pianificazione. I buoni confini dell'area includono:

- un edificio o un campus;
- un fuso orario;
- un dipartimento con propri amministratori;
- un calendario o una risoluzione temporale; O
- una politica comune di prenotazione e privacy.

Utilizza le stanze per le risorse individuali riservate dalle persone.

## Impostazioni dell'area

L'amministrazione dell'area controlla le impostazioni come:

- fuso orario;
- programmazione basata sul tempo o sul periodo;
- orari di apertura e chiusura;
- risoluzione per fasce orarie e durata predefinita;
- finestre di prenotazione anticipata e cancellazione;
- durata massima della prenotazione e limiti di utilizzo;
- riservatezza;
- approvazione, promemoria e conferma;
- registrazione; E
- tipo di prenotazione predefinito.

Le impostazioni salvate per un'area esistente vengono archiviate nel database.

!!! important

    `areadefaults.inc.php` fornisce valori predefiniti per le aree **new**. La modifica non aggiorna le aree esistenti. Modifica le aree esistenti tramite **Rooms**.

## Impostazioni della stanza

Dai ad ogni stanza un nome unico e riconoscibile. Le descrizioni possono includere istruzioni su capacità, attrezzatura, accessibilità o posizione.

I campi di contatto dell'amministratore possono essere utilizzati per la notifica e la gestione delegata. Mantieni aggiornati gli indirizzi, soprattutto quando gli amministratori di area o sala ricevono messaggi di prenotazione.

## Modalità periodo

La modalità Periodo sostituisce gli orari dell'orologio con intervalli denominati, ad esempio lezioni o turni. Definire i periodi in configurazione prima di creare o modificare un'area che li utilizzi.

Le modifiche all'orario in tempo reale possono influenzare il modo in cui vengono visualizzate le prenotazioni esistenti. Pianificare e testare modifiche significative del periodo prima di applicarle in produzione.

## Campi della stanza personalizzati

MRBS può visualizzare colonne di database aggiuntive sulle stanze. I campi personalizzati richiedono una modifica dello schema e una configurazione per le etichette o le opzioni di selezione.

Eseguire prima il backup del database e seguire le regole dei campi personalizzati nel documento originale `INSTALL` per MRBS 1.12.2.