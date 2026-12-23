# Testi e traduzioni

MRBS separa il vocabolario dell'applicazione, i termini specifici del sito, le pagine della Guida e questo manuale di MkDocs. Scegli il livello corretto in modo che gli aggiornamenti rimangano gestibili.

| Compito | Posizione corretta |
| --- | --- |
| Rinominare un'etichetta per un'installazione | `$vocab_override` in `config.inc.php` |
| Aggiungi o migliora una lingua dell'interfaccia utente MRBS | `web/lang/lang.<language>` |
| Traduci o personalizza la pagina della Guida interna all'applicazione | `web/site_faq/site_faq_<language>.html` |
| Traduci questo manuale | Un file con suffisso linguistico di seguito `docs/` |

## Sostituisci la formulazione per un sito

Non modificare un file di lingua fornito semplicemente per rinominare "Sala" o modificare il titolo del sito. Trova il token in `web/lang/lang.en`, quindi sovrascrivilo:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

L'ordine dell'indice è sempre la lingua, quindi il token: `$vocab_override[LANG][TOKEN]`.

I token utili definiti dal sito includono:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

I token dei campi personalizzati sono descritti in [Campi personalizzati](custom-fields.md). Le descrizioni dei tipi di prenotazione utilizzano `type.X`, dove `X` è il codice del tipo configurato.

Le sostituzioni sopravvivono a un aggiornamento perché risiedono nella configurazione del sito. Ricontrolla il loro significato se una versione modifica il token originale o il suo contesto.

## Mantenere i segnaposto di formattazione

Le stringhe linguistiche possono contenere marcatori `printf` come `%s`, `%d` o forme posizionali come `%1$d`. Conserva ogni indicatore e il suo tipo. Una traduzione può riordinare gli argomenti solo con la forma posizionale.

Conserva anche i frammenti HTML intenzionali, la semantica della punteggiatura e gli spazi circostanti. Testare le stringhe con conteggi pari a zero, uno e molti, ove applicabile.

Per i plurali usare MessageFormatter includendo `other`. Senza `intl` sono disponibili solo `one` per 1 e `other`.

I limiti di prenotazione, il numero di iscritti e la reimpostazione delle password ora usano MessageFormatter. I vecchi formati `sprintf` in `$vocab_override` funzionano ancora, ma con valori denominati generano un avviso di deprecazione.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

I messaggi di importazione per nuove aree, sale e conteggi degli eventi ora usano MessageFormatter. La sintassi ICU degli apostrofi funziona anche senza `intl`.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## Selezionare la lingua dell'interfaccia

Per impostazione predefinita, MRBS sceglie una lingua dal browser:

```php
$disable_automatic_language_changing = false;
```

Per forzare una lingua:

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

Il token deve corrispondere a un file `web/lang/lang.*` disponibile. La selezione della lingua per date e orari può essere sostituita separatamente:

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` deve essere supportato anche dal sistema operativo del server. `$cli_language` controlla i comandi eseguiti all'esterno del browser. Per la diagnosi, `$language_debug = true` scrive le informazioni sulla lingua e sulle impostazioni locali nel registro degli errori; disabilitarlo di nuovo dopo aver risolto il problema.

## Aggiungere o mantenere una lingua dell'applicazione

Il file inglese è il riferimento e il fallback. Per creare una lingua il cui token rilevato è `xx`:

```console
cp web/lang/lang.en web/lang/lang.xx
```

Quindi:

1. Conserva la riga di apertura PHP e ogni chiave `$vocab`.
2. Traduci i valori delle stringhe, non i nomi dei token.
3. Salva il file come UTF-8.
4. Non utilizzare entità HTML tranne `&nbsp;`; scrivere direttamente i caratteri UTF-8.
5. Conserva i marcatori di sostituzione e il markup intenzionale.
6. Convalida la sintassi PHP.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### Controlla la completezza

Rimuovi dalla directory web le vecchie copie di `checklang.php`.

Esegui `check_language.php` su una copia di prova. Solo gli amministratori elencati in `$auth['check_language_users']` possono accedervi.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

Seleziona la lingua e simula l’aggiornamento dei file. Controlla le chiavi duplicate prima di salvare le modifiche. L’aggiornamento salva l’originale come `lang.xx.old`.

## Tradurre la pagina della Guida interna all'applicazione

Il testo della guida non proviene da `$vocab`. Viene memorizzato separatamente:

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

Seleziona il suffisso senza trattino basso:

```php
$faqfilelang = 'de';
```

Valori precedenti come `'_de'` sono accettati per compatibilità ma deprecati. L'impostazione è indipendente dalla lingua del browser, quindi verifica che le domande frequenti selezionate corrispondano al pubblico previsto. Le modifiche locali ai file FAQ spediti devono essere registrate e riapplicate o unite durante un aggiornamento.

## Traduci questo manuale

Il sito Web della documentazione utilizza file di suffisso:

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

L'inglese è la lingua di riserva della documentazione. Questi file non influiscono sull'interfaccia dell'applicazione MRBS né sulla relativa pagina della Guida.

## Flusso di lavoro sicuro per l'aggiornamento

1. Inserisci la dicitura solo sito in `$vocab_override`.
2. Conserva un elenco dei file delle lingue e delle domande frequenti gestiti localmente.
3. Confronta un nuovo `lang.en` con la versione precedente per i token aggiunti o modificati.
4. Esegui `php -l` su ogni file di lingua modificato.
5. Esegui `check_language.php` su un'istanza di sviluppo limitata.
6. Esamina separatamente le modifiche alle domande frequenti.
7. Verifica tutte le lingue attive prima della distribuzione.

## Lista di controllo per la verifica

- Il rilevamento del browser e l'impostazione predefinita forzata selezionano la lingua prevista.
- I token mancanti vengono mostrati in un inglese comprensibile.
- La navigazione, i moduli, gli errori, le approvazioni e le pagine di amministrazione vengono visualizzati correttamente.
- `%s`, `%d` e gli indicatori di posizione ricevono i valori corretti.
- Date, ore, giorni feriali e fusi orari utilizzano le impostazioni internazionali previste.
- Gli oggetti e i corpi dei messaggi di posta elettronica, i report, le esportazioni e i processi da riga di comando utilizzano la lingua prevista.
- I campi personalizzati, i tipi di prenotazione, i segnaposto e i messaggi di convalida vengono tradotti.
- La pagina della Guida utilizza il file `site_faq` previsto.
- I log non contengono debug persistente della lingua o valori di moduli sensibili.
