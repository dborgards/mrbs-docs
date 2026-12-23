# 설정 참조

이 페이지는 일반적인 작업을 MRBS 1.14.2의 관련 설정 그룹에 매핑합니다. 신뢰할 수 있는 기본값과 자세한 설명은 1.14.2 릴리스의 `web/systemdefaults.inc.php` 및 `web/areadefaults.inc.php`에 남아 있습니다.

## 핵심 설정

| 일 | 환경 |
| --- | --- |
| 설치 시간대 설정 | `$timezone` |
| MySQL 또는 PostgreSQL를 선택하세요. | `$dbsys` |
| 데이터베이스 액세스 설정 | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| 테이블 접두사 변경 | `$db_tbl_prefix` |
| 기본 URL 동작 설정 | `$url_base` 및 관련 URL 설정 |
| 다중 사이트 활성화 | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[비밀번호 재설정](../authentication/database.md)

`db`에서 비밀번호를 재설정하려면 `$url_base`에 프로토콜, 호스트, 경로를 포함한 전체 공개 URL을 설정하세요. 그렇지 않으면 링크가 숨겨지고 요청 시 로그인 화면으로 돌아갑니다.

## 달력 및 디스플레이

| 일 | 환경 |
| --- | --- |
| 기본 보기 | `$default_view` |
| 주 시작 | `$weekstarts` |
| 평일 근무 | `$weekdays` |
| 미니캘린더 | `$display_mincals` |
| 타임라인 | `$show_timeline` |
| 날짜 및 시간 형식 | `$datetime_formats` |
| 키오스크 모드 | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

`$clipped` 설정을 제거하세요. 월간 보기에는 여전히 `$clipped_month` 설정을 사용합니다.

## 인증 및 액세스

| 일 | 환경 |
| --- | --- |
| 인증 선택 | `$auth["type"]` |
| 세션 방법 선택 | `$auth["session"]` |
| 로그아웃된 액세스 거부 | `$auth['deny_public_access']` |
| 예약을 관리자로 제한 | `$auth['only_admin_can_book']` |
| 관리자에게 정책을 준수하도록 요구 | `$auth['admin_must_obey_policies']` |
| 설정 LDAP | `$ldap_*` 설정 |
| 설정 SAML | `$auth['saml']` 설정 |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · 비밀번호 재설정 | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

24시간이 지난 후 첫 요청에서 프로필을 갱신합니다. 간격을 0으로 설정하면 갱신을 끕니다. PHP 내부 처리기를 사용하면 MRBS가 세션을 암호화하지 않습니다.

## 이메일

| 일 | 환경 |
| --- | --- |
| 전송 방식 선택 | `$mail_settings['admin_backend']` |
| 보내는 사람 | `$mail_settings['from']` |
| 기본 수신자 | `$mail_settings['recipients']` |
| 예약 이벤트 | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP 연결 | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| iCalendar 첨부 | `$mail_settings['icalendar']` |

## 보고서 및 내보내기

| 일 | 환경 |
| --- | --- |
| 기본 보고서 범위 | `$default_report_days` |
| CSV 구분 기호 및 인코딩 | `$csv_*` 설정 |
| 공개 보고서 키 | `$report_keys_enabled`, `$report_keys` |
| 공용 공간/회의실 허용 목록 | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## 영역 기본값

`web/areadefaults.inc.php`에는 다음에 대한 새 영역 기본값이 포함되어 있습니다.

- 시간 또는 기간 모드.
- 시간 간격 및 운영 시간.
- 사전 예약 및 기간 제한.
- 사용 제한.
- 개인정보 보호.
- 승인, 알림 및 확인.
- 등록.
- 예약 유형.

웹 인터페이스를 통해 기존 영역을 설정합니다.

[예약 정책](../admin-guide/booking-policies.md) · `$exempt_types`
