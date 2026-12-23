# 텍스트 및 번역

MRBS는 응용 프로그램 어휘, 사이트별 문구, 도움말 페이지 및 이 MkDocs 설명서를 구분합니다. 업그레이드를 관리할 수 있도록 올바른 계층을 선택하십시오.

| 작업 | 올바른 위치 |
| --- | --- |
| 한 번의 설치에 대한 레이블 이름 바꾸기 | `$vocab_override`의 `config.inc.php` |
| MRBS UI 언어 추가 또는 개선 | `web/lang/lang.<language>` |
| 애플리케이션 내 도움말 페이지 번역 또는 사용자 정의 | `web/site_faq/site_faq_<language>.html` |
| 이 매뉴얼을 번역하세요 | 아래 언어 접미사 파일 `docs/` |

## 한 사이트의 문구 재정의

단지 "Room"의 이름을 바꾸거나 사이트 제목을 변경하기 위해 제공된 언어 파일을 편집하지 마십시오. `web/lang/lang.en`에서 토큰을 찾은 후 재정의하세요.

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

색인 순서는 항상 언어이고 그 다음이 토큰입니다: `$vocab_override[LANG][TOKEN]`.

유용한 사이트 정의 토큰은 다음과 같습니다.

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

사용자 정의 필드 토큰은 [사용자 정의 필드](custom-fields.md)에 설명되어 있습니다. 예약 유형 설명에는 `type.X`가 사용됩니다. 여기서 `X`는 설정된 유형 코드입니다.

재정의는 사이트 설정에 있으므로 업그레이드 후에도 유지됩니다. 릴리스로 인해 원래 토큰이나 해당 컨텍스트가 변경되면 의미를 다시 확인하세요.

## 대체 마커 보존

언어 문자열에는 `printf` 표시(예: `%s`, `%d`) 또는 위치 형식(예: `%1$d`)이 포함될 수 있습니다. 모든 마커와 해당 유형을 보존합니다. 번역에서는 위치 형식을 통해서만 인수의 순서를 바꿀 수 있습니다.

또한 의도적인 HTML 조각, 구두점 의미 및 주변 공백을 보존합니다. 해당되는 경우 0, 1 및 다수의 개수로 문자열을 테스트합니다.

복수형에는 MessageFormatter를 사용하고 `other`를 포함하세요. `intl`이 없으면 1에 해당하는 `one`과 `other`만 지원합니다.

예약 제한, 등록 인원 및 비밀번호 재설정 메시지에 이제 MessageFormatter를 사용합니다. `$vocab_override`의 기존 `sprintf` 형식도 계속 작동하지만 이름이 지정된 값을 전달하면 사용 중단 경고가 표시됩니다.

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

캘린더를 가져올 때 새 구역과 회의실, 일정 수에 관한 메시지에 MessageFormatter를 사용합니다. `intl` 없이도 ICU 아포스트로피 구문을 사용할 수 있습니다.

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## 인터페이스 언어 선택

기본적으로 MRBS는 브라우저에서 언어를 선택합니다.

```php
$disable_automatic_language_changing = false;
```

하나의 언어를 강제하려면 다음을 수행하십시오.

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

토큰은 사용 가능한 `web/lang/lang.*` 파일과 일치해야 합니다. 날짜 및 시간에 대한 로캘 선택은 별도로 재정의될 수 있습니다.

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale`는 서버 운영 체제에서도 지원되어야 합니다. `$cli_language` 제어 명령은 브라우저 외부에서 실행됩니다. 진단을 위해 `$language_debug = true`는 오류 로그에 언어 및 로케일 정보를 기록합니다. 문제 해결 후 다시 비활성화하십시오.

## 애플리케이션 언어 추가 또는 유지 관리

영어 파일은 참조 및 대체 파일입니다. 감지된 토큰이 `xx`인 언어를 생성하려면:

```console
cp web/lang/lang.en web/lang/lang.xx
```

그런 다음:

1. PHP 시작 줄과 모든 `$vocab` 키를 유지하세요.
2. 토큰 이름이 아닌 문자열 값을 번역합니다.
3. 파일을 UTF-8로 저장합니다.
4. `&nbsp;`를 제외한 HTML 엔터티를 사용하지 마세요. UTF-8 문자를 직접 작성합니다.
5. 대체 마커와 의도적인 마크업을 유지합니다.
6. PHP 구문을 확인하세요.

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### 완전성 확인

웹 디렉터리에 남아 있는 이전 `checklang.php` 사본을 모두 삭제하세요.

테스트용 복사본에서 `check_language.php` 파일을 실행하세요. `$auth['check_language_users']` 목록에 있는 관리자만 접근할 수 있습니다.

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

언어를 선택하고 먼저 파일에 쓰지 않고 업데이트를 시험 실행하세요. 변경 사항을 저장하기 전에 중복 키를 확인하세요. 실제로 업데이트하면 원본이 `lang.xx.old` 파일로 저장됩니다.

## 애플리케이션 내 도움말 페이지 번역

도움말 텍스트는 `$vocab`에서 제공되지 않습니다. 별도로 저장됩니다.

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

밑줄 없이 접미사를 선택하세요.

```php
$faqfilelang = 'de';
```

`'_de'`와 같은 이전 값은 호환성을 위해 허용되지만 더 이상 사용되지 않습니다. 설정은 브라우저 언어와 무관하므로 선택한 FAQ가 의도한 청중과 일치하는지 테스트하십시오. 제공된 FAQ 파일에 대한 로컬 편집 내용을 기록하고 업그레이드 중에 다시 적용하거나 병합해야 합니다.

## 이 매뉴얼을 번역하세요

설명서 웹사이트에서는 접미사 파일을 사용합니다.

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

영어는 문서 대체입니다. 이러한 파일은 MRBS 애플리케이션 UI 또는 도움말 페이지에 영향을 주지 않습니다.

## 업그레이드가 안전한 워크플로우

1. `$vocab_override`에 사이트 전용 문구를 입력하세요.
2. 로컬로 유지 관리되는 언어 및 FAQ 파일 목록을 유지하십시오.
3. 추가되거나 변경된 토큰에 대해 새 `lang.en`를 이전 버전과 비교하세요.
4. 변경된 모든 언어 파일에 대해 `php -l`를 실행하세요.
5. 제한된 개발 인스턴스에서 `check_language.php`를 실행하세요.
6. FAQ 변경사항을 별도로 검토하세요.
7. 배포하기 전에 모든 활성 언어를 테스트하십시오.

## 검증 체크리스트

- 브라우저 감지 및 강제 기본값은 예상 언어를 선택합니다.
- 누락된 토큰은 이해할 수 있는 영어로 대체됩니다.
- 탐색, 양식, 오류, 승인 및 관리 페이지가 올바르게 렌더링됩니다.
- `%s`, `%d` 및 위치 마커는 올바른 값을 받습니다.
- 날짜, 시간, 주중 및 시간대는 의도한 로케일을 사용합니다.
- 이메일 제목과 본문, 보고서, 내보내기 및 명령줄 작업에서는 의도한 언어를 사용합니다.
- 사용자 정의 필드, 예약 유형, 자리 표시자 및 확인 메시지가 번역됩니다.
- 도움말 페이지에서는 예상되는 `site_faq` 파일을 사용합니다.
- 로그에는 지속적인 언어 디버깅이나 민감한 양식 값이 포함되어 있지 않습니다.
