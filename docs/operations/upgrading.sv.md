# Uppgraderar

Behandla en MRBS-uppgradering som en ändring av både programmet och databasen.

## Innan uppgraderingen

1. Läs versionskommentarerna för varje version som korsas.
2. Säkerhetskopiera databasen och kontrollera att den kan återställas.
3. Säkerhetskopiera `config.inc.php`, anpassade teman, FAQ-filer för webbplatsen och andra lokala ändringar.
4. Spela in den aktuella PHP, databas, autentisering och e-postkonfiguration.
5. Schemalägg ett underhållsfönster för produktionssystem.

!!! warning

    Skriv inte över installationen och anta att lokala ändringar kommer att överleva. Jämför din konfiguration med det nya exemplet och använd avsiktliga åsidosättningar igen.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[Versionsinformation för MRBS 1.14.2](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[Sessioner med kakor](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- Om `$auth['session_cookie']['secret']` saknas, är tomt eller har kvar det gamla standardvärdet skapar MRBS en slumpmässig signeringsnyckel och sparar den i databasen. Användarna måste logga in igen.
- `$auth['session_cookie']['include_ip']` fungerar nu. Med standardvärdet `true` krävs ny inloggning när IP-adressen ändras. Välj bara `false` om täta adressbyten försvårar åtkomsten.

## 1.14.0 → 1.14.1 {#calendar-url}

**Importera en kalender via URL**

Använd den slutliga HTTP- eller HTTPS-adressen. Värdnamnet får bara peka på offentliga IP-adresser och webbservern måste kunna nå värden direkt. MRBS följer inte omdirigeringar.

Ladda ned kalendrar från intranät eller privata adresser och importera dem som filer.

## 1.13.x → 1.14.0

- Ta bort gamla kopior av `checklang.php` från webbkatalogen. Kör [`check_language.php`](../admin-guide/text-and-translations.md) på en testkopia. Endast administratörer som finns med i `$auth['check_language_users']` har åtkomst.
- Metoden [`config`](../authentication/index.md) innehåller inte längre exempelkonton. Ange egna användare i `$auth['user']` i `config.inc.php`.
- [LDAP](../authentication/ldap.md)-inloggning med lösenord kräver som standard LDAPS eller StartTLS. Om StartTLS misslyckas avvisas anslutningen alltid.
- [POP3](../authentication/external.md#pop3) med USER/PASS kräver som standard en krypterad anslutning.
- [SMTP](../admin-guide/email.md) med autentisering kräver som standard TLS. Om `$smtp_settings['secure']` är tomt används STARTTLS.

!!! warning

    Låt dessa undantag vara inaktiverade. Annars kan lösenord exponeras på nätverket.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

Med `db` kräver lösenordsåterställning att `$url_base` innehåller den fullständiga offentliga webbadressen med protokoll, värd och sökväg. Annars döljs länken och förfrågningar går tillbaka till inloggningen.

```php
$url_base = "https://example.org/mrbs";
```

- För `ext` och `nw` ska argument med mellanslag anges i en array. Strängar delas vid blanktecken även inom citattecken.
- CSV-exporten lägger till en apostrof före text som börjar med `=`, `+`, `-`, `@`, `TAB`, `CR`. Tal ändras inte.
- Ta bort `$clipped`. Månadsvyn använder fortfarande `$clipped_month`.

[Externt program](../authentication/external.md) · [Sök och rapporter](../user-guide/search-and-reports.md)

## Ersätt programfiler

Installera innehållet i `web/` i en ny katalog. Om du skriver över den gamla kan föråldrade filer bli kvar.

I synnerhet:

- börja från den nya `config.inc.php-sample`;
- överför nödvändiga värden från den gamla `config.inc.php`;
- återanvända anpassade teman och FAQ-innehåll medvetet; och
- ersätt inte nya standardfiler med gamla kopior.

## Databasuppgradering

Standardschemat ligger kvar på version 82. Kör inte installationsskripten igen.

MRBS uppgraderar historiska scheman som stöds automatiskt när programmet körs första gången. Det kan begära databasuppgifter med rättigheter att ändra tabeller.

Använd ett särskilt uppgraderingskonto om programmets vanliga databaskonto inte får ändra schemat.

## Verifiering

Kontrollera värd och sökväg i återställningslänken. Boka samma rum och tid samtidigt från två sessioner. Bara en bokning ska lyckas.

Efter uppgradering, testa:

- logga in och ut;
- administratörsåtkomst;
- dag-, vecka- och månadsvyer;
- skapa, redigera och ta bort;
- återkommande bokningar;
- godkännande och registrering där aktiverat;
- söka, rapportera och exportera;
- e-postleverans; och
- bakgrund eller integrationsvägar som LDAP, SAML eller CMS-inloggning.

Kontrollera administratörssidan **Hjälp** för de förväntade MRBS- och schemaversionerna.

## Återställ

En återställning kräver både de tidigare programfilerna och en kompatibel databassäkerhetskopiering. Om du endast återställer filerna kan det gamla programmet vara anslutet till ett nyare schema.
