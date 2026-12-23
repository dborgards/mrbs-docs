# Справочник по конфигурации

На этой странице типовые задачи сопоставлены с соответствующими группами настроек MRBS 1.14.2. Официальные значения по умолчанию и подробные комментарии находятся в файлах `web/systemdefaults.inc.php` и `web/areadefaults.inc.php` версии 1.14.2.

## Основные настройки

| Задача | Настройка |
| --- | --- |
| Установите часовой пояс установки | `$timezone` |
| Выберите MySQL или PostgreSQL. | `$dbsys` |
| Настроить доступ к базе данных | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Изменить префикс таблицы | `$db_tbl_prefix` |
| Установить поведение базового URL-адреса | `$url_base` и соответствующие настройки URL-адреса. |
| Включить мультисайт | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Сброс пароля](../authentication/database.md)

Для сброса пароля при использовании `db` укажите в `$url_base` полный публичный URL с протоколом, именем сервера и путём. Иначе ссылка скрыта, а запросы перенаправляются на страницу входа.

## Календарь и дисплей

| Задача | Настройка |
| --- | --- |
| Вид по умолчанию | `$default_view` |
| Начало недели | `$weekstarts` |
| Рабочие будни | `$weekdays` |
| Мини-календари | `$display_mincals` |
| Хронология | `$show_timeline` |
| Форматы даты и времени | `$datetime_formats` |
| Режим киоска | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Удалите `$clipped`. Для просмотра по месяцам по-прежнему используется `$clipped_month`.

## Аутентификация и доступ

| Задача | Настройка |
| --- | --- |
| Выберите аутентификацию | `$auth["type"]` |
| Выберите метод сеанса | `$auth["session"]` |
| Запретить доступ без выхода | `$auth['deny_public_access']` |
| Ограничить бронирование администраторам | `$auth['only_admin_can_book']` |
| Требовать от администраторов соблюдения политики | `$auth['admin_must_obey_policies']` |
| Настроить LDAP | `$ldap_*` настройки |
| Настроить SAML | `$auth['saml']` настройки |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Сброс пароля | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Первый запрос через 24 часа обновляет профиль. Интервал 0 отключает обновление. При использовании встроенного обработчика PHP система MRBS не шифрует данные сеансов.

## электронная почта

| Задача | Настройка |
| --- | --- |
| Выберите способ отправки | `$mail_settings['admin_backend']` |
| Отправитель | `$mail_settings['from']` |
| Получатели по умолчанию | `$mail_settings['recipients']` |
| Бронирование мероприятий | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP соединение | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Прикрепить iCalendar | `$mail_settings['icalendar']` |

## Отчеты и экспорт

| Задача | Настройка |
| --- | --- |
| Диапазон отчета по умолчанию | `$default_report_days` |
| Разделители и кодирование CSV | `$csv_*` настройки |
| Ключи общедоступного отчета | `$report_keys_enabled`, `$report_keys` |
| Разрешенный список общественных мест/комнат | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Настройки области по умолчанию

`web/areadefaults.inc.php` содержит значения по умолчанию для новой области для:

- режим времени или периода;
- разрешение и часы работы;
- лимиты аванса и продолжительности;
- лимиты использования;
- конфиденциальность;
- утверждение, напоминания и подтверждения;
- регистрация; и
- типы бронирования.

Настройте существующие области через веб-интерфейс.

[Политика бронирования](../admin-guide/booking-policies.md) · `$exempt_types`
