# RT-BUS 작업 이력

## 기록 정책

- 모든 문서 변경은 날짜, 목적, 변경 파일, 핵심 변경점, 변경 이유를 남긴다.
- 신규 요청을 반영할 때 기존 기록은 삭제하지 않고 누적한다.

## 2026-03-04

### 작업 1: MCI vs ESB 비교 및 목표 아키텍처 문서화

- 목적: 사용자 요청에 따라 MCI/ESB 비교와 목표 아키텍처를 기록
- 변경 파일:
  - `docs/mci-esb-target-architecture.md`
- 핵심 변경점:
  - 비교표 작성
  - 상위 아키텍처 다이어그램 작성
  - 계층별 책임, 흐름, 비기능 요구사항, 로드맵 작성
- 변경 이유:
  - 개념 설명을 문서로 재사용 가능하게 보관하기 위함

### 작업 2: 아키텍처 문서 체계화 및 상세화

- 목적: "구체화 + 모든 기록" 요청 반영
- 변경 파일:
  - `docs/README.md`
  - `docs/mci-esb-target-architecture.md`
  - `docs/target-architecture-spec.md`
  - `docs/interface-contracts.md`
  - `docs/operational-runbook.md`
  - `docs/architecture-decision-log.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - 문서 인덱스 및 기록 규칙 정의
  - 상세 배포/성능/DR/보안 정책 명시
  - 동기 API/비동기 이벤트 계약과 오류 모델 명시
  - 운영 알람/장애 대응 런북 작성
  - ADR 형식으로 핵심 결정 근거 기록
- 변경 이유:
  - 설계/운영/의사결정을 분리 기록하여 추적성과 유지보수성을 확보하기 위함

### 작업 3: 실구성값/스키마/온콜 승인 플로우 확정

- 목적: 사용자 요청 `1, 2, 3 진행` 반영
- 변경 파일:
  - `docs/README.md`
  - `docs/mci-esb-target-architecture.md`
  - `docs/target-architecture-spec.md`
  - `docs/system-endpoint-queue-inventory.md`
  - `docs/interface-contracts.md`
  - `docs/operational-runbook.md`
  - `docs/oncall-escalation-policy.md`
  - `docs/architecture-decision-log.md`
  - `schemas/README.md`
  - `schemas/api/arrivals-response.v1.json`
  - `schemas/api/route-vehicles-response.v1.json`
  - `schemas/api/fare-estimate-request.v1.json`
  - `schemas/api/fare-estimate-response.v1.json`
  - `schemas/api/error-response.v1.json`
  - `schemas/internal/canonical-arrival-query.v1.json`
  - `schemas/events/bus-position-updated.v1.json`
  - `schemas/events/dispatch-changed.v1.json`
  - `schemas/events/fare-settled.v1.json`
  - `schemas/events/integration-failed.v1.json`
  - `docs/work-log.md`
- 핵심 변경점:
  - 운영 엔드포인트/큐 명명 규칙 및 실구성 인벤토리 문서화
  - API/이벤트/Canonical JSON Schema 파일 생성
  - 런북에 역할 기반 승인 플로우 반영 및 온콜 정책 분리
  - ADR 추가(스키마 우선/온콜 승인 표준화)
- 변경 이유:
  - 구현/운영/장애대응 시 문서와 계약 간 불일치를 줄이고 추적성을 강화하기 위함

### 작업 4: 프로그램 구현 착수용 개발 계획 수립

- 목적: 사용자 요청 "지금까지 기록으로 개발계획 수립" 반영
- 변경 파일:
  - `docs/development-plan.md`
  - `docs/README.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - 8주 기준 마일스톤, 스프린트 백로그, 품질 게이트 정의
  - API/이벤트/운영 문서를 기준으로 구현 순서 확정
  - 즉시 실행 가능한 착수 체크리스트 추가
- 변경 이유:
  - 설계 문서에서 구현 단계로 전환하기 위한 실행 계획 필요

### 작업 5: Sprint 1 실행 티켓 작성

- 목적: 사용자 요청 "Sprint 1 티켓 작성" 반영
- 변경 파일:
  - `docs/sprint-1-tickets.md`
  - `docs/README.md`
  - `docs/development-plan.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - Sprint 1을 12개 실행 티켓으로 분해(ID, 우선순위, SP, 의존성, 담당 역할, AC 포함)
  - 문서 인덱스와 개발 계획서에 티켓 문서 링크 연결
  - Sprint 완료 기준과 산출물 정의
- 변경 이유:
  - Sprint 1 즉시 실행 가능하도록 작업 단위를 명확히 하기 위함

### 작업 6: S1-001 저장소 기본 구조 실제 생성

- 목적: 사용자 요청 "S1-001 실제 코드 및 폴더 생성 진행" 반영
- 변경 파일:
  - `apps/README.md`
  - `services/README.md`
  - `adapters/README.md`
  - `infra/README.md`
  - `tests/README.md`
  - `scripts/README.md`
  - `docs/sprint-1-tickets.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - 루트에 `apps`, `services`, `adapters`, `infra`, `tests`, `scripts` 디렉터리 생성
  - 각 디렉터리에 목적/소유 역할/포함 범위/제외 범위 문서화
  - Sprint 보드에서 `S1-001` 상태를 `Done (2026-03-04)`로 갱신
- 변경 이유:
  - Sprint 1 부트스트랩의 첫 실행 티켓을 완료해 후속 티켓(S1-002~) 착수 기반 확보

### 작업 7: S1-002 공통 설정/코딩 규칙 초기화

- 목적: 사용자 요청 "S1-002 진행해" 반영
- 변경 파일:
  - `.editorconfig`
  - `.gitattributes`
  - `.gitignore`
  - `scripts/code-style.ps1`
  - `scripts/README.md`
  - `docs/coding-rules.md`
  - `docs/README.md`
  - `docs/sprint-1-tickets.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - 에디터/줄바꿈/ignore 기준 파일 초기화
  - 단일 명령 스타일 검사 및 자동수정 스크립트 추가(`check`, `fix`)
  - 스타일 검사 실행 검증(실패 -> fix -> 성공) 완료
  - Sprint 보드에서 `S1-002` 상태를 `Done (2026-03-04)`로 갱신
- 변경 이유:
  - 코딩 규칙을 코드와 명령으로 고정하여 Sprint 1 후속 티켓의 품질 기준을 통일하기 위함

### 작업 8: S1-003 trace_id 공통 모듈 구현

- 목적: 사용자 요청 "S1-003 진행해" 반영
- 변경 파일:
  - `services/__init__.py`
  - `services/common/__init__.py`
  - `services/common/trace_context.py`
  - `tests/__init__.py`
  - `tests/unit/__init__.py`
  - `tests/unit/test_trace_context.py`
  - `docs/sprint-1-tickets.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - 요청 헤더 기반 `trace_id`, `request_id` 생성/전파 유틸리티 구현
  - 응답 payload/로그 필드에 동일 ID를 포함하는 helper 구현
  - 단위테스트 4건 작성 및 통과 확인
  - Sprint 보드에서 `S1-003` 상태를 `Done (2026-03-04)`로 갱신
- 변경 이유:
  - 이후 API/오류/스키마 모듈에서 공통 추적 컨텍스트를 재사용하기 위한 기반 확보

### 작업 9: S1-004 표준 오류 응답 모듈 구현

- 목적: 사용자 요청 "S1-004 로 진행해" 반영
- 변경 파일:
  - `services/common/error_response.py`
  - `services/common/__init__.py`
  - `tests/unit/test_error_response.py`
  - `docs/sprint-1-tickets.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - 표준 오류코드별 상태/재시도 매핑(`ERROR_SPECS`) 구현
  - `AppError`와 오류 응답 생성 함수 구현
  - 오류 응답 스키마 적합성 포함 단위테스트 5건 작성
  - Sprint 보드에서 `S1-004` 상태를 `Done (2026-03-04)`로 갱신
- 변경 이유:
  - 이후 스키마 검증 모듈(S1-005) 및 API MVP 단계에서 일관된 오류 모델을 재사용하기 위함

### 작업 10: S1-005 JSON Schema 검증 모듈 구현

- 목적: 사용자 요청 "S1-005 진행해" 반영
- 변경 파일:
  - `services/common/schema_validation.py`
  - `services/common/__init__.py`
  - `tests/unit/test_schema_validation.py`
  - `docs/sprint-1-tickets.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - 스키마 경로 해석/로딩/검증 공통 모듈 구현
  - 지원 도메인(`api`, `events`, `internal`)과 경로 검증 로직 구현
  - 검증 실패 시 `VALIDATION_ERROR` 표준 오류 응답 반환 함수 구현
  - 성공/실패 케이스 단위테스트 6건 작성 및 전체 테스트 통과 확인
  - Sprint 보드에서 `S1-005` 상태를 `Done (2026-03-04)`로 갱신
- 변경 이유:
  - 계약 기반 개발을 코드 수준에서 강제하고 이후 S1-006 계약 테스트 자동화를 위한 기반을 확보하기 위함

### 작업 11: S1-006 계약 테스트 스위트 작성

- 목적: 사용자 요청 "S1-006 진행해" 반영
- 변경 파일:
  - `tests/contract/__init__.py`
  - `tests/contract/test_contract_schemas.py`
  - `scripts/run-contract-tests.ps1`
  - `scripts/README.md`
  - `docs/sprint-1-tickets.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - 계약 테스트 10건(API 5, 이벤트 4, 내부 1) 자동 실행 스위트 구현
  - 계약 테스트 전용 실행 스크립트 추가
  - 전체 테스트(25건) 및 코드 스타일 검사 통과 확인
  - Sprint 보드에서 `S1-006` 상태를 `Done (2026-03-04)`로 갱신
- 변경 이유:
  - 스키마 계약 준수를 테스트 게이트로 강제하기 위한 기반 확보

### 작업 12: S1-007 CI 파이프라인(계약 테스트 게이트) 구성

- 목적: 사용자 요청 "다음 S1-007 진행해" 반영
- 변경 파일:
  - `.github/workflows/ci-contract-gate.yml`
  - `scripts/run-ci-gate.ps1`
  - `scripts/README.md`
  - `docs/ci-pipeline.md`
  - `docs/README.md`
  - `docs/sprint-1-tickets.md`
  - `docs/work-log.md`
- 핵심 변경점:
  - PR/Push 트리거 CI 워크플로우 추가(`contract-gate`, timeout 5분)
  - 코드스타일/계약테스트/유닛테스트 게이트 스크립트 구현
  - `.ci-logs` 로그 수집 및 아티팩트 업로드 구성
  - 브랜치 보호에서 필수 상태체크 설정 방법 문서화
  - Sprint 보드에서 `S1-007` 상태를 `Done (2026-03-04)`로 갱신
- 변경 이유:
  - S1-010 스모크 테스트 전에 PR 병합 품질 게이트를 자동화하여 회귀 유입을 차단하기 위함
