# services

## 목적
- 도메인 서비스와 공통 비즈니스 로직을 관리한다.
- 애플리케이션 계층에서 재사용 가능한 모듈을 제공한다.

## 소유 역할
- Core API Team (`Backend-1`, `Backend-2`)

## 포함 범위
- 도메인 서비스
- 공통 유틸리티(`trace_id`, `error_response`, `schema_validation` 예정)

## 제외 범위
- 프로세스 엔트리포인트 (`apps`)
- 인프라 배포 코드 (`infra`)
