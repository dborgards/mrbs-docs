# 설치

MRBS 설치는 애플리케이션 파일, 데이터베이스 테이블, 사이트 설정의 세 부분으로 설정됩니다.

## 1. 애플리케이션 파일 설치

MRBS 1.14.2를 다운로드하여 웹 서버의 공개 디렉터리 밖에 압축을 풉니다. MRBS를 제공할 URL에 `web/` 디렉터리의 내용을 게시하세요.

예를 들면:

```console
curl -fL https://github.com/meeting-room-booking-system/mrbs-code/archive/refs/tags/v1.14.2.tar.gz -o mrbs-1.14.2.tar.gz
tar -xzf mrbs-1.14.2.tar.gz
cd mrbs-code-1.14.2
cp -R web /var/www/mrbs
```

`/var/www/mrbs`가 응용프로그램 문서 루트이거나 전용 경로로 노출되도록 웹 서버를 설정합니다.

!!! warning "애플리케이션 디렉터리만 게시"

    이 릴리스에는 `web/` 외부의 데이터베이스 스크립트와 프로젝트 파일이 포함되어 있습니다. 공개적으로 액세스할 수 있을 필요는 없습니다.

## 2. 데이터베이스 생성

=== "MySQL 또는 MariaDB"

    데이터베이스를 생성한 후 릴리스와 함께 제공된 스키마를 로드합니다.

    ```console
    mysqladmin create mrbs
    mysql mrbs < tables.my.sql
    ```

=== "PostgreSQL"

    UTF-8 데이터베이스를 생성하고 PostgreSQL 스키마를 로드합니다.

    ```console
    createdb -E UTF8 -T template0 mrbs
    psql -a -f tables.pg.sql mrbs
    ```

    애플리케이션용 데이터베이스 계정에 명시적인 권한이 필요한 경우 `grant.pg.sql`을 검토하세요.

스키마 스크립트는 `mrbs_` 테이블 접두사를 사용합니다. `$db_tbl_prefix`을 변경하는 경우 동일한 접두사를 스키마에 일관되게 적용하세요.

## 3. 설정 만들기

샘플 파일을 복사합니다.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

`config.inc.php`를 편집하고 최소한 시간대와 데이터베이스 연결을 설정하세요.

```php
$timezone = "Europe/Berlin";

$url_base = "https://rooms.example.org";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

`$db_login` 및 `$db_password` 값을 웹 루트 외부의 파일에 저장하세요. `config.inc.php` 파일에서 절대 경로로 불러오세요.

`/etc/mrbs/database-secrets.php`

```php
<?php
$db_login = "mrbs";
$db_password = "replace-this-password";
```

PostgreSQL의 경우 다음을 사용하세요.

```php
$dbsys = "pgsql";
```

웹 서버 계정과 신뢰할 수 있는 관리자에게만 두 파일의 읽기 권한을 부여하세요.

`db`에서 비밀번호를 재설정하려면 `$url_base`에 프로토콜, 호스트, 경로를 포함한 전체 공개 URL을 설정하세요. 그렇지 않으면 링크가 숨겨지고 요청 시 로그인 화면으로 돌아갑니다.

## 4. 열기 MRBS

설정된 URL을 방문하세요. 예:

```text
https://rooms.example.org/
```

기본 `db` 인증 방법을 사용하면 MRBS에서 첫 번째 관리자를 생성하라는 메시지가 표시됩니다. [첫 번째 설정](first-setup.md)로 계속하세요.

## 설정 소유권

`systemdefaults.inc.php` 또는 `areadefaults.inc.php`를 수정하지 마세요. 재정의해야 하는 설정만 `config.inc.php`에 복사하세요.

업그레이드 중에 이러한 분리가 중요합니다.

- `systemdefaults.inc.php`에는 애플리케이션 기본값이 포함되어 있습니다.
- `areadefaults.inc.php`에는 새로 생성된 영역에 대한 기본값이 포함되어 있습니다.
- `config.inc.php`에는 설치별 재정의가 포함되어 있습니다.
