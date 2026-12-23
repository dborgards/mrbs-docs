# 업그레이드 중

애플리케이션 및 데이터베이스 변경에 따라 MRBS 업그레이드를 계획하세요.

## 업그레이드 전

1. 교차되는 모든 버전에 대한 릴리스 노트를 읽어보세요.
2. 데이터베이스를 백업하고 복원할 수 있는지 확인하십시오.
3. `config.inc.php`, 사용자 정의 테마, 사이트 FAQ 파일 및 기타 로컬 변경 사항을 백업하세요.
4. 현재 PHP, 데이터베이스, 인증 및 메일 설정을 기록합니다.
5. 프로덕션 시스템에 대한 유지 관리 기간을 예약합니다.

!!! warning

    설치를 덮어쓰지 말고 로컬 변경 사항이 유지된다고 가정하십시오. 설정을 새 샘플과 비교하고 의도적인 재정의를 다시 적용하세요.

## 1.14.1 → 1.14.2 {#cookie-upgrade}

[MRBS 1.14.2 릴리스 노트](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

[쿠키 기반 세션](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

- `$auth['session_cookie']['secret']` 설정이 없거나 비어 있거나 이전 기본값 그대로이면 MRBS가 임의의 서명 키를 생성하여 데이터베이스에 저장합니다. 사용자는 다시 로그인해야 합니다.
- 이제 `$auth['session_cookie']['include_ip']` 설정이 적용됩니다. 기본값인 `true`을 사용하면 IP 주소가 바뀔 때 다시 로그인해야 합니다. 주소가 자주 바뀌어 이용에 문제가 있을 때만 `false`로 설정하세요.

## 1.14.0 → 1.14.1 {#calendar-url}

**URL로 캘린더 가져오기**

최종 HTTP 또는 HTTPS URL을 사용하세요. 호스트 이름은 공인 IP 주소로만 확인되어야 하며 웹 서버에서 호스트에 직접 연결할 수 있어야 합니다. MRBS는 리디렉션을 따르지 않습니다.

인트라넷 또는 사설 주소에 있는 캘린더는 다운로드한 다음 파일로 가져오세요.

## 1.13.x → 1.14.0

- 웹 디렉터리에 남아 있는 이전 `checklang.php` 사본을 모두 삭제하세요. 테스트용 복사본에서 [`check_language.php`](../admin-guide/text-and-translations.md) 파일을 실행하세요. `$auth['check_language_users']` 목록에 있는 관리자만 접근할 수 있습니다.
- [`config`](../authentication/index.md) 방식에서 더 이상 예제 계정을 제공하지 않습니다. `config.inc.php` 파일의 `$auth['user']` 항목에 사용자를 직접 등록하세요.
- [LDAP](../authentication/ldap.md) 비밀번호 인증에는 기본적으로 LDAPS 또는 StartTLS가 필요합니다. StartTLS가 실패하면 항상 연결을 거부합니다.
- [POP3](../authentication/external.md#pop3) USER/PASS 인증에는 기본적으로 암호화된 연결이 필요합니다.
- 인증을 사용하는 [SMTP](../admin-guide/email.md)에는 기본적으로 TLS가 필요합니다. `$smtp_settings['secure']` 값이 비어 있으면 STARTTLS를 사용합니다.

!!! warning

    다음 예외 설정은 비활성화된 상태로 두세요. 활성화하면 네트워크에서 비밀번호가 노출될 수 있습니다.

    ```php
    $ldap_allow_insecure_auth = false;
    $pop3_allow_insecure_auth = false;
    $smtp_settings['allow_insecure_auth'] = false;
    ```

## 1.12.x → 1.13.x

`db`에서 비밀번호를 재설정하려면 `$url_base`에 프로토콜, 호스트, 경로를 포함한 전체 공개 URL을 설정하세요. 그렇지 않으면 링크가 숨겨지고 요청 시 로그인 화면으로 돌아갑니다.

```php
$url_base = "https://example.org/mrbs";
```

- `ext`와 `nw`에서 공백이 있는 인수는 배열로 전달하세요. 문자열은 따옴표 안에서도 공백을 기준으로 나뉩니다.
- CSV 내보내기는 `=`, `+`, `-`, `@`, `TAB`, `CR` 문자로 시작하는 텍스트 앞에 작은따옴표를 붙입니다. 숫자는 그대로 유지합니다.
- `$clipped` 설정을 제거하세요. 월간 보기에는 여전히 `$clipped_month` 설정을 사용합니다.

[외부 프로그램](../authentication/external.md) · [검색 및 보고서](../user-guide/search-and-reports.md)

## 애플리케이션 파일 교체

`web/`의 내용을 새 디렉터리에 설치하세요. 기존 디렉터리에 덮어쓰면 오래된 파일이 남을 수 있습니다.

특히:

- 새로운 `config.inc.php-sample`부터 시작하세요.
- 이전 `config.inc.php`에서 필요한 값을 전송합니다.
- 사용자 정의 테마와 FAQ 콘텐츠를 의도적으로 다시 적용합니다.
- 새 기본 파일을 이전 복사본으로 바꾸지 마십시오.

## 데이터베이스 업그레이드

표준 스키마 버전은 82로 유지됩니다. 설치 스크립트를 다시 실행하지 마세요.

MRBS 애플리케이션이 처음 실행될 때 지원되는 기록 스키마를 자동으로 업그레이드합니다. 테이블을 변경할 수 있는 권한이 있는 데이터베이스 자격 증명을 요청할 수 있습니다.

일반 애플리케이션 계정으로 스키마를 변경할 수 없는 경우 전용 업그레이드 계정을 사용하십시오.

## 검증

재설정 이메일 링크의 호스트와 경로를 확인하세요. 두 세션에서 같은 회의실과 시간대를 동시에 예약해 한 건만 성공하는지 확인하세요.

업그레이드 후 다음을 테스트하세요.

- 로그인 및 로그아웃.
- 관리자 액세스.
- 일별, 주별, 월별 보기.
- 생성, 편집 및 삭제.
- 반복 예약.
- 활성화된 경우 승인 및 등록
- 검색, 보고 및 내보내기.
- 이메일 전달.
- LDAP, SAML 또는 CMS 로그인과 같은 백그라운드 또는 통합 경로.

예상되는 MRBS 및 스키마 버전은 관리자 **도움말** 페이지에서 확인하세요.

## 롤백

롤백에는 이전 애플리케이션 파일과 호환되는 데이터베이스 백업이 모두 필요합니다. 파일만 복원하면 이전 애플리케이션이 최신 스키마에 연결될 수 있습니다.