# scripts

## 목적
- 반복 작업 자동화 스크립트를 관리한다.
- 개발/검증/운영 보조 스크립트를 분리한다.

## 소유 역할
- Platform Team (`Platform-1`) + SRE Team (`SRE-1`)

## 포함 범위
- 로컬 부트스트랩 스크립트
- 테스트 실행/검증 보조 스크립트

## 제외 범위
- 애플리케이션 런타임 코드 (`apps`, `services`)
- 인프라 선언형 설정 (`infra`)

## 코드 스타일 명령
- 체크: `powershell -ExecutionPolicy Bypass -File scripts\code-style.ps1 -Mode check`
- 자동 수정: `powershell -ExecutionPolicy Bypass -File scripts\code-style.ps1 -Mode fix`

## 계약 테스트 명령
- 실행: `powershell -ExecutionPolicy Bypass -File scripts\run-contract-tests.ps1`

## CI 게이트 명령
- 실행: `powershell -ExecutionPolicy Bypass -File scripts\run-ci-gate.ps1 -LogDir ".ci-logs"`
