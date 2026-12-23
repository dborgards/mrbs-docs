# Примечания к выпуску MRBS 1.14.2

[Обновление](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Сеансы с использованием cookie](../operations/upgrading.md#cookie-upgrade) · MRBS игнорирует старый общеизвестный ключ подписи и по умолчанию привязывает сеансы с cookie к IP-адресу клиента.
- У каждого сеанса с cookie свой срок действия. При сохранении сеанса в таблице `variables` больше не появляются лишние строки.
- [Multisite](../operations/multisite.md) · В `site` укажите имя одного каталога. Для `.`, `..` и имён, содержащих `/`, `\` или нулевой байт, MRBS возвращает HTTP 403.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · По умолчанию MRBS скрывает имена пользователей, пароли, ключи сброса паролей и доступа к отчётам в данных GET и POST в журнале ошибок.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Импорт календаря по URL](../operations/upgrading.md#calendar-url) · Укажите конечный URL с протоколом HTTP или HTTPS. Имя узла должно разрешаться только в публичные IP-адреса. Веб-серверу нужен прямой доступ к узлу. MRBS не следует перенаправлениям.
- MRBS блокирует перенаправления на другие сайты через специально сформированные ссылки для входа.
- Администраторы пользователей не могут изменять учётные записи с уровнем доступа выше своего.
- Перед отправкой сведений по электронной почте MRBS проверяет право на изменение исходного бронирования. При откате изменений система удаляет уведомления из очереди.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Сообщения об импорте новых зон, помещений и количестве событий теперь используют MessageFormatter. Синтаксис ICU для апострофов работает и без `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- В этой версии устранены уязвимости XSS в сообщениях при импорте календаря и в представлении для печати DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Метод [`config`](../authentication/index.md) больше не содержит примеров учётных записей. Укажите своих пользователей в `$auth['user']` в файле `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- По умолчанию для входа в [LDAP](../authentication/ldap.md) с паролем требуется LDAPS или StartTLS. При сбое StartTLS соединение всегда отклоняется.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- Для [POP3](../authentication/external.md#pop3) с USER/PASS по умолчанию требуется зашифрованное соединение.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Для [SMTP](../admin-guide/email.md) с аутентификацией по умолчанию требуется TLS. Если значение `$smtp_settings['secure']` пусто, используется STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Удалите из веб-каталога все старые копии `checklang.php`. Запустите [`check_language.php`](../admin-guide/text-and-translations.md) на тестовой копии. Доступ разрешён только администраторам из списка `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Для сообщений о лимитах бронирования, числе участников и сбросе пароля теперь используется MessageFormatter. Старые шаблоны `sprintf` в `$vocab_override` продолжают работать, но при передаче именованных значений появляется предупреждение об устаревшем синтаксисе.
- Храните `$db_login` и `$db_password` в файле за пределами корневого каталога сайта. Подключите его в [`config.inc.php`](../admin-guide/config-file.md) по абсолютному пути.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- При импорте календаря MRBS экранирует имена файлов перед выводом для защиты от XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Транзакция в базе данных предотвращает двойное бронирование одного помещения на одно время при одновременных запросах.
- При смене типа бронирования форма заново проверяет максимальную длительность. Задайте исключения отдельно для времени и периодов.
- В PostgreSQL снова можно переименовывать помещения. В сообщениях об ошибках области правильно отображаются спецсимволы. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Для `ext` и `nw` передавайте аргументы с пробелами в массиве. Строки разделяются по пробельным символам даже внутри кавычек.
- Удалите `$clipped`. Для просмотра по месяцам по-прежнему используется `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Сохранять маркеры замещения](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Для сброса пароля при использовании `db` укажите в `$url_base` полный публичный URL с протоколом, именем сервера и путём. Иначе ссылка скрыта, а запросы перенаправляются на страницу входа. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- При экспорте в CSV перед текстом, начинающимся с `=`, `+`, `-`, `@`, `TAB`, `CR`, добавляется апостроф. Числа не меняются. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Только администраторы бронирований могут запрашивать дополнительные сведения. Обычные пользователи могут отправлять напоминания только о своих бронированиях. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
