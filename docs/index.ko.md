---
hide:
  - navigation
  - toc
---

# 서류 흔적이 없는 회의실

MRBS는 회의실 및 기타 공유 리소스를 예약할 수 있는 무료 웹 기반 애플리케이션입니다. 이 매뉴얼은 **MRBS 1.12.2**을 다루고 있습니다.

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **설치 MRBS**

    ---

    PHP 및 데이터베이스를 준비하고 애플리케이션을 설치한 후 초기 설정을 완료합니다.

    [:octicons-arrow-right-24: 시작하기](getting-started/requirements.md)

-   :material-calendar-edit:{ .lg .middle } **캘린더 사용**

    ---

    회의실을 찾고, 예약을 생성하고, 반복 회의를 관리하세요.

    [:octicons-arrow-right-24: 사용자 가이드](user-guide/calendar.md)

-   :material-shield-account-outline:{ .lg .middle } **설치 실행**

    ---

    영역, 회의실, 사용자, 인증, 이메일, 예약 정책을 구성합니다.

    [:octicons-arrow-right-24: 관리자 가이드](admin-guide/areas-and-rooms.md)

-   :material-server-security:{ .lg .middle } **안전하게 운행하세요**

    ---

    업그레이드를 계획하고, 배포를 보호하고, 문제를 해결하고, 데이터베이스를 유지 관리합니다.

    [:octicons-arrow-right-24: 운영안내](operations/security.md)

</div>

## 당신의 길을 선택하세요

=== "새로 설치"

    1. [요구 사항](getting-started/requirements.md)를 확인하세요.
    2. [설치 가이드](getting-started/installation.md)을 팔로우하세요.
    3. [첫 번째 설정](getting-started/first-setup.md)를 완성하세요.

=== "기존 설치"

    1. [업그레이드 가이드](operations/upgrading.md)를 읽어보세요.
    2. 데이터베이스와 구성을 모두 백업합니다.
    3. [1.12.2 릴리스 노트](reference/release-notes.md)를 검토하세요.

=== "뭔가를 구성해야 합니다"

    [구성 개요](admin-guide/configuration.md)로 시작한 다음 [구성 참조](reference/configuration.md)를 사용하여 관련 설정을 찾습니다.

!!! info "릴리스별 문서"

    본 매뉴얼에서는 MRBS 1.12.2에 대해 설명하고 있습니다. 개발 브랜치 또는 이전 릴리스의 설정 및 동작은 다를 수 있습니다.

## MRBS가 제공하는 것

- 일, 주, 월, 연도 달력 보기
- 유연한 반복 예약
- 충돌 방지 및 구성 가능한 예약 정책
- MySQL 및 PostgreSQL 지원
- 다중 인증 백엔드 및 액세스 수준
- 이메일 알림, 보고서 및 캘린더 내보내기
- 다국어 및 지역별 구성

MRBS는 GNU General Public License에 따라 배포됩니다. 소스 코드, 다운로드 및 문제 추적은 [MRBS GitHub의 프로젝트](https://github.com/meeting-room-booking-system/mrbs-code)에서 제공됩니다.