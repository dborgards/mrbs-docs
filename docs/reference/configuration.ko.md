# 설정 참조

이 페이지는 일반적인 작업을 MRBS 1.12.2의 관련 설정 그룹에 매핑합니다. 신뢰할 수 있는 기본값과 자세한 설명은 1.12.2 릴리스의 `web/systemdefaults.inc.php` 및 `web/areadefaults.inc.php`에 남아 있습니다.

## 핵심 설정

| 일 | 환경 |
| --- | --- |
| 설치 시간대 설정 | `$timezone` |
| MySQL 또는 PostgreSQL를 선택하세요. | `$dbsys` |
| 데이터베이스 액세스 설정 | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| 테이블 접두사 변경 | `$db_tbl_prefix` |
| 기본 URL 동작 설정 | `$url_base` 및 관련 URL 설정 |
| 다중 사이트 활성화 | `$multisite` |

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

## 이메일

| 일 | 환경 |
| --- | --- |
| 전송 방식 선택 | `$mail_settings['admin_backend']` |
| 보내는 사람 | `$mail_settings['from']` |
| 기본 수신자 | `$mail_settings['recipients']` |
| 예약 이벤트 | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP 연결 | `$smtp_settings` |
| iCalendar 첨부 | `$mail_settings['icalendar']` |

## 보고서 및 내보내기

| 일 | 환경 |
| --- | --- |
| 기본 보고서 범위 | `$default_report_days` |
| CSV 구분 기호 및 인코딩 | `$csv_*` 설정 |
| 공개 보고서 키 | `$report_keys_enabled`, `$report_keys` |
| 공용 공간/회의실 허용 목록 | `$report_open_areas`, `$report_open_rooms` |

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
