# MRBS 1.14.2 릴리스 노트

[업그레이드 중](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [쿠키 기반 세션](../operations/upgrading.md#cookie-upgrade) · MRBS는 기존에 공개된 서명 키를 무시하며 기본적으로 쿠키 세션을 클라이언트 IP 주소에 연결합니다.
- 각 쿠키 세션은 자체 만료 시간을 유지합니다. 세션을 저장할 때마다 `variables` 테이블에 행이 추가되던 문제가 해결되었습니다.
- [Multisite](../operations/multisite.md) · `site`에는 디렉터리 이름 하나만 지정하세요. `.`, `..` 또는 `/`, `\`, 널 바이트가 포함된 이름을 지정하면 MRBS가 HTTP 403을 반환합니다.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · 기본적으로 MRBS는 오류 로그의 GET 및 POST 데이터에서 사용자 이름, 비밀번호, 비밀번호 재설정 키와 보고서 키를 가립니다.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [URL로 캘린더 가져오기](../operations/upgrading.md#calendar-url) · 최종 HTTP 또는 HTTPS URL을 사용하세요. 호스트 이름은 공인 IP 주소로만 확인되어야 하며 웹 서버에서 호스트에 직접 연결할 수 있어야 합니다. MRBS는 리디렉션을 따르지 않습니다.
- MRBS는 조작된 로그인 링크를 통해 다른 사이트로 리디렉션되는 것을 차단합니다.
- 사용자 관리자는 자신보다 접근 권한 수준이 높은 계정을 편집할 수 없습니다.
- MRBS는 이메일로 세부 정보를 보내기 전에 원래 예약을 수정할 권한이 있는지 확인합니다. 변경 사항이 롤백되면 전송 대기 중인 알림을 삭제합니다.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · 캘린더를 가져올 때 새 구역과 회의실, 일정 수에 관한 메시지에 MessageFormatter를 사용합니다. `intl` 없이도 ICU 아포스트로피 구문을 사용할 수 있습니다.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- 이 버전에서는 캘린더 가져오기 메시지와 DataTables 인쇄 화면의 XSS 취약점을 수정했습니다.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- [`config`](../authentication/index.md) 방식에서 더 이상 예제 계정을 제공하지 않습니다. `config.inc.php` 파일의 `$auth['user']` 항목에 사용자를 직접 등록하세요.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- [LDAP](../authentication/ldap.md) 비밀번호 인증에는 기본적으로 LDAPS 또는 StartTLS가 필요합니다. StartTLS가 실패하면 항상 연결을 거부합니다.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) USER/PASS 인증에는 기본적으로 암호화된 연결이 필요합니다.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- 인증을 사용하는 [SMTP](../admin-guide/email.md)에는 기본적으로 TLS가 필요합니다. `$smtp_settings['secure']` 값이 비어 있으면 STARTTLS를 사용합니다.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- 웹 디렉터리에 남아 있는 이전 `checklang.php` 사본을 모두 삭제하세요. 테스트용 복사본에서 [`check_language.php`](../admin-guide/text-and-translations.md) 파일을 실행하세요. `$auth['check_language_users']` 목록에 있는 관리자만 접근할 수 있습니다.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- 예약 제한, 등록 인원 및 비밀번호 재설정 메시지에 이제 MessageFormatter를 사용합니다. `$vocab_override`의 기존 `sprintf` 형식도 계속 작동하지만 이름이 지정된 값을 전달하면 사용 중단 경고가 표시됩니다.
- `$db_login` 및 `$db_password` 값을 웹 루트 외부의 파일에 저장하세요. [`config.inc.php`](../admin-guide/config-file.md) 파일에서 절대 경로로 불러오세요.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- 캘린더를 가져올 때 MRBS는 XSS 방지를 위해 파일 이름을 이스케이프한 후 표시합니다. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- 데이터베이스 트랜잭션으로 동시에 들어온 요청이 같은 회의실을 같은 시간에 중복 예약하는 것을 방지합니다.
- 예약 유형을 변경하면 양식에서 최대 예약 시간을 다시 확인합니다. 시간과 교시 모드의 예외는 따로 설정하세요.
- PostgreSQL에서 회의실 이름을 다시 변경할 수 있습니다. 구역 오류 메시지의 특수 문자가 올바르게 표시됩니다. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- `ext`와 `nw`에서 공백이 있는 인수는 배열로 전달하세요. 문자열은 따옴표 안에서도 공백을 기준으로 나뉩니다.
- `$clipped` 설정을 제거하세요. 월간 보기에는 여전히 `$clipped_month` 설정을 사용합니다.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [대체 마커 보존](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- `db`에서 비밀번호를 재설정하려면 `$url_base`에 프로토콜, 호스트, 경로를 포함한 전체 공개 URL을 설정하세요. 그렇지 않으면 링크가 숨겨지고 요청 시 로그인 화면으로 돌아갑니다. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV 내보내기는 `=`, `+`, `-`, `@`, `TAB`, `CR` 문자로 시작하는 텍스트 앞에 작은따옴표를 붙입니다. 숫자는 그대로 유지합니다. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- 예약 관리자만 추가 정보를 요청할 수 있습니다. 일반 사용자는 본인 예약에 대해서만 알림을 보낼 수 있습니다. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)