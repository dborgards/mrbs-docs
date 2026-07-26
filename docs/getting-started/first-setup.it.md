# Prima configurazione

Completa questi passaggi prima di aprire MRBS agli utenti regolari.

## Crea il primo amministratore

Il metodo di autenticazione predefinito è `db`. In una nuova installazione MRBS ti chiede di creare il primo account amministratore.

Utilizza un account univoco con una password complessa. Crea account non amministratori separati per le normali prenotazioni invece di utilizzare l'account amministratore per il lavoro quotidiano.

Se hai selezionato un altro backend di autenticazione, definisci la mappatura dell'amministratore prima di continuare. Vedi [Autenticazione](../authentication/index.md).

## Crea un'area

Un'**area** raggruppa le stanze che condividono una posizione, un orario o una politica di prenotazione. Gli esempi includono un edificio, un ufficio, un campus o una raccolta di attrezzature.

1. Accedi come amministratore.
2. Apri **Camere**.
3. Aggiungi un'area.
4. Imposta il fuso orario, gli orari di apertura, la risoluzione temporale e la politica di prenotazione.
5. Salvare la zona.

Le impostazioni dell'area memorizzate nel database si applicano a quell'area. Le modifiche a `areadefaults.inc.php` o sostituzioni equivalenti influiscono solo sulle aree create successivamente.

## Crea una stanza

Ogni risorsa prenotabile è rappresentata come una stanza.

1. Apri l'area da **Rooms**.
2. Aggiungi una stanza.
3. Dategli un nome e una descrizione chiari.
4. Aggiungi i dettagli di contatto o l'indirizzo di un amministratore, se richiesto.
5. Salva la stanza.

Le stanze possono rappresentare qualcosa di più di semplici sale riunioni fisiche, ad esempio veicoli, attrezzature, scrivanie o spazi didattici.

## Effettua una prenotazione di prova

Apri una visualizzazione del calendario, scegli una fascia oraria disponibile e crea una breve prenotazione di prova. Verificare che:

- la prenotazione appare nella camera e nel fuso orario previsti;
- un'altra prenotazione sovrapposta viene respinta;
- l'ideatore può modificare o cancellare la prenotazione;
- un amministratore può gestirlo; e
- i destinatari e-mail configurati ricevono un messaggio.

Elimina la prenotazione di prova una volta completata la verifica.

## Esaminare l'installazione

Come amministratore, apri **Help** e conferma:

- MRBS riporta la versione 1.12.2;
- il sistema di database previsto è connesso;
- le modalità di autenticazione e di sessione previste siano attive;
- l'ora del server e il fuso orario della sala sono corretti; e
- richiesto PHP le estensioni sono caricate.

Poi rivedi:

- [Sicurezza](../operations/security.md)
- [Utenti e permessi](../admin-guide/users-and-permissions.md)
- [Politiche di prenotazione](../admin-guide/booking-policies.md)
- [Notifiche e-mail](../admin-guide/email.md)