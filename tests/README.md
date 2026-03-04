# tests

## 목적
- 단위/계약/통합/E2E 테스트 코드를 분리 관리한다.
- 품질 게이트를 자동화하는 테스트 자산을 제공한다.

## 소유 역할
- QA Team (`QA-1`) + 각 개발 스트림 공동 소유

## 포함 범위
- Unit/Contract/Integration/E2E 테스트
- 테스트 데이터/픽스처

## 제외 범위
- 운영 스크립트 (`scripts`)
- 인프라 프로비저닝 코드 (`infra`)

## 현재 구조
- `tests/unit`: 공통 모듈 단위 테스트
- `tests/contract`: 스키마 계약 테스트

## 실행 명령
- 전체 테스트: `python -m unittest discover -s tests -p "test_*.py" -v`
- 계약 테스트: `powershell -ExecutionPolicy Bypass -File scripts\run-contract-tests.ps1`
