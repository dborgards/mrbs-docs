# 보안

보안은 웹 서버, PHP, 데이터베이스, MRBS 설정 및 선택한 ID 공급자에 따라 달라집니다.

## 소프트웨어를 최신 상태로 유지

- **1.14.2** · MRBS는 기존에 공개된 서명 키를 무시하며 기본적으로 쿠키 세션을 클라이언트 IP 주소에 연결합니다.
- **1.14.1** · MRBS는 조작된 로그인 링크를 통해 다른 사이트로 리디렉션되는 것을 차단합니다.
- **1.14.0** · 이 버전에서는 캘린더 가져오기 메시지와 DataTables 인쇄 화면의 XSS 취약점을 수정했습니다.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    웹 디렉터리에 남아 있는 이전 `checklang.php` 사본을 모두 삭제하세요.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 릴리스 노트](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

PHP, 데이터베이스, 웹 서버 및 운영 체제를 지원되는 공급업체 수명 주기 내에서 유지하세요.

## 설정 및 전송 보호

- HTTPS에 MRBS를 제공하세요.
- `config.inc.php`에 대한 액세스를 제한하세요.
- 데이터베이스, SMTP, LDAP 및 API 자격 증명을 소스 제어 외부에 유지하세요.
- TLS 피어와 호스트 이름을 확인하세요.
- 노출이 의심되면 자격 증명을 교체하세요.

## 데이터베이스 권한

애플리케이션 전용 데이터베이스 계정을 사용하고 필요한 권한만 부여하세요. 운영 여건이 허락하면 업그레이드용 스키마 변경 계정을 별도로 사용합니다.

백업에는 예약 및 사용자 데이터가 포함되며 프로덕션 데이터베이스와 동일한 보호가 필요합니다.

## 공개 액세스

로그아웃 동작을 명시적으로 검토합니다.

- 예약 세부정보 가시성.
- 개인 예약.
- 검색 및 공개 보고서.
- 키오스크 모드.
- 달력 수출.
- 등록 이름.

모든 액세스에 세션이 필요한 경우 `$auth['deny_public_access']`를 사용하세요.

## 설치 파일

웹 서버를 통해 테스트 유틸리티, SQL 스크립트, 백업, 로그 또는 설정 복사본을 노출하지 마십시오. `testdata.php`와 같은 파일은 테스트용이므로 공개적으로 접근할 수 있는 상태로 유지되어서는 안 됩니다.

## 로깅

자격 증명이나 개인 예약 콘텐츠 없이 운영 오류를 기록합니다. 자격 증명 로깅은 기본적으로 비활성화되어 있으며 비활성화된 상태로 유지되어야 합니다.
{: #credentials }

```php
$auth['log_credentials'] = false;
```

기본적으로 MRBS는 오류 로그의 GET 및 POST 데이터에서 사용자 이름, 비밀번호, 비밀번호 재설정 키와 보고서 키를 가립니다.

## 정기 검토

정기적으로 검토:

- 관리자 계정
- 영역 및 회의실 관리자 연락처
- 공개 보고서 키.
- 신원 제공자 비밀.
- 백업 복원.
- 종속성 및 릴리스 업데이트.
- 예상치 못한 액세스에 대한 웹 및 애플리케이션 로그.
