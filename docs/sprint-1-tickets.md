# RT-BUS Sprint 1 티켓 백로그

## 1) Sprint 목표

- 1주 내 부트스트랩 완료
- 저장소 구조, 공통 모듈, 계약 테스트 CI, 로컬 실행 환경을 사용 가능한 상태로 만든다.
- Sprint 2에서 API MVP 코딩을 바로 시작할 수 있도록 기반 품질 게이트를 확보한다.

## 2) Sprint 기간/용량

- 기간: 1주 (5영업일)
- 기준 용량: 26 SP
- 목표 완료율: 100%

## 3) 티켓 보드

| 티켓 | 제목 | 스트림 | 우선순위 | 예상(SP) | 선행 티켓 | 담당(역할) | 상태 |
|---|---|---|---|---:|---|---|---|
| S1-001 | 저장소 기본 구조 생성 | Platform | P0 | 3 | - | Platform-1 | Done (2026-03-04) |
| S1-002 | 공통 설정/코딩 규칙 초기화 | Platform | P1 | 2 | S1-001 | Platform-1 | Done (2026-03-04) |
| S1-003 | `trace_id` 공통 모듈 구현 | Core API | P0 | 3 | S1-001 | Backend-1 | Done (2026-03-04) |
| S1-004 | 표준 오류 응답 모듈 구현 | Core API | P0 | 3 | S1-001 | Backend-2 | Done (2026-03-04) |
| S1-005 | JSON Schema 검증 모듈 구현 | QA | P0 | 3 | S1-001 | QA-1 | Done (2026-03-04) |
| S1-006 | 계약 테스트 스위트 작성 | QA | P0 | 4 | S1-003,S1-004,S1-005 | QA-1 | Done (2026-03-04) |
| S1-007 | CI 파이프라인(계약 테스트 게이트) 구성 | Platform | P0 | 3 | S1-006 | Platform-2 | Done (2026-03-04) |
| S1-008 | `docker-compose` 로컬 런타임 구성 | Platform | P0 | 3 | S1-001 | Platform-2 | Todo |
| S1-009 | 로컬 부트스트랩 스크립트/문서 작성 | Platform | P1 | 1 | S1-008 | Platform-1 | Todo |
| S1-010 | Sprint 1 통합 스모크 테스트 | SRE/QA | P0 | 2 | S1-007,S1-008,S1-009 | SRE-1 | Todo |
| S1-011 | Sprint 1 회고 및 Sprint 2 진입 승인 | PM/Lead | P1 | 1 | S1-010 | Lead | Todo |
| S1-012 | Sprint 2 착수 준비(티켓 확정) | PM/Lead | P1 | 1 | S1-011 | Lead | Todo |

## 4) 티켓 상세

### S1-001 저장소 기본 구조 생성

- 설명: `apps`, `services`, `adapters`, `infra`, `tests`, `scripts` 디렉터리를 생성하고 기본 README를 배치한다.
- 실행 결과 (2026-03-04):
1. `apps/README.md` 생성
2. `services/README.md` 생성
3. `adapters/README.md` 생성
4. `infra/README.md` 생성
5. `tests/README.md` 생성
6. `scripts/README.md` 생성
- 수용 기준:
1. 루트 구조가 개발 계획서와 일치한다.
2. 각 디렉터리에 목적/소유자 문서가 존재한다.
3. 빈 저장소 클론 후 1분 내 구조 확인이 가능하다.
- 산출물:
1. 디렉터리 구조
2. 각 폴더 README

### S1-002 공통 설정/코딩 규칙 초기화

- 설명: 린트/포맷/에디터 설정과 기본 `.gitignore`를 추가한다.
- 실행 결과 (2026-03-04):
1. `/.editorconfig` 추가
2. `/.gitattributes` 추가
3. `/.gitignore` 추가
4. `/scripts/code-style.ps1` 추가 (check/fix 모드)
5. [coding-rules.md](d:\77.project\2026\003.RT-BUS\docs\coding-rules.md) 문서 추가
6. 스타일 명령 검증: `check` 실패 확인 -> `fix` 적용 -> `check` 성공
- 수용 기준:
1. 코드 스타일 검사 명령 1개로 실행 가능하다.
2. 포맷터 적용 전후 변경이 재현 가능하다.
3. 민감 파일이 `.gitignore`에 포함된다.
- 산출물:
1. 린트/포맷 설정 파일
2. `.gitignore`

### S1-003 `trace_id` 공통 모듈 구현

- 설명: 요청 수신 시 `trace_id`, `request_id` 생성/전파 유틸리티를 구현한다.
- 실행 결과 (2026-03-04):
1. `/services/common/trace_context.py` 구현
2. `/services/common/__init__.py` export 구성
3. `/tests/unit/test_trace_context.py` 단위테스트 4건 작성
4. 테스트 패키지 초기화 추가(`/tests/__init__.py`, `/tests/unit/__init__.py`)
5. 테스트 실행 결과: `python -m unittest discover -s tests -p "test_*.py" -v` -> 4 passed
- 수용 기준:
1. 입력 헤더가 없으면 자동 생성한다.
2. 응답/로그에 동일 ID가 포함된다.
3. 단위 테스트 3건 이상 통과한다.
- 산출물:
1. 추적 모듈 코드
2. 단위 테스트

### S1-004 표준 오류 응답 모듈 구현

- 설명: `schemas/api/error-response.v1.json`에 맞는 오류 변환기를 구현한다.
- 실행 결과 (2026-03-04):
1. `/services/common/error_response.py` 구현
2. 코드-상태/재시도 매핑 테이블(`ERROR_SPECS`) 구성
3. 예외 타입(`AppError`) 및 오류 응답 빌더 함수 구현
4. `/tests/unit/test_error_response.py` 단위테스트 5건 작성
5. 테스트 실행 결과: `python -m unittest discover -s tests -p "test_*.py" -v` -> 9 passed
- 수용 기준:
1. 표준 코드(`VALIDATION_ERROR` 등) 매핑이 구현된다.
2. HTTP 상태와 오류 코드가 일관되게 반환된다.
3. 스키마 검증 테스트를 통과한다.
- 산출물:
1. 오류 변환 모듈
2. 오류 매핑 표(코드 주석 또는 문서)

### S1-005 JSON Schema 검증 모듈 구현

- 설명: API/이벤트 payload를 스키마 파일로 검증하는 공통 모듈을 구현한다.
- 실행 결과 (2026-03-04):
1. `/services/common/schema_validation.py` 구현
2. 지원 경로: `schemas/api`, `schemas/events`, `schemas/internal`
3. 검증 실패 시 `VALIDATION_ERROR` 표준 오류 응답 반환 함수 구현
4. `/tests/unit/test_schema_validation.py` 단위테스트 6건 작성
5. 테스트 실행 결과: `python -m unittest discover -s tests -p "test_*.py" -v` -> 15 passed
- 수용 기준:
1. `schemas/api`, `schemas/events`, `schemas/internal` 경로를 지원한다.
2. 스키마 불일치 시 표준 오류를 반환한다.
3. 성공/실패 케이스 테스트 각각 3건 이상 통과한다.
- 산출물:
1. 스키마 검증 모듈
2. 테스트 코드

### S1-006 계약 테스트 스위트 작성

- 설명: 인터페이스 계약서의 예시 payload를 기반으로 계약 테스트를 작성한다.
- 실행 결과 (2026-03-04):
1. `/tests/contract/test_contract_schemas.py` 작성
2. API 스키마 5종 검증 테스트 작성
3. 이벤트 스키마 4종 검증 테스트 작성
4. 내부 Canonical 스키마 1종 검증 테스트 작성
5. `/scripts/run-contract-tests.ps1` 실행 스크립트 추가
6. 실행 결과: `powershell -ExecutionPolicy Bypass -File scripts\run-contract-tests.ps1` -> 10 passed
- 수용 기준:
1. API 스키마 5종 검증 테스트가 자동 실행된다.
2. 이벤트 스키마 4종 검증 테스트가 자동 실행된다.
3. 내부 Canonical 스키마 1종 검증 테스트가 자동 실행된다.
- 산출물:
1. 계약 테스트 스위트
2. 테스트 실행 스크립트

### S1-007 CI 파이프라인(계약 테스트 게이트) 구성

- 설명: PR마다 계약 테스트가 통과해야 병합 가능한 게이트를 설정한다.
- 실행 결과 (2026-03-04):
1. `/.github/workflows/ci-contract-gate.yml` 추가
2. `/scripts/run-ci-gate.ps1` 추가 (style + contract + unit gate, 로그 생성)
3. `/docs/ci-pipeline.md` 추가 (브랜치 보호 수동 설정 포함)
4. 로그 아티팩트 경로 `.ci-logs/*` 규격화
5. 로컬 검증: `powershell -ExecutionPolicy Bypass -File scripts\run-ci-gate.ps1 -LogDir ".ci-logs"` -> PASS
- 수용 기준:
1. PR에서 계약 테스트 실패 시 머지가 차단된다.
2. 성공/실패 로그가 CI 아티팩트로 남는다.
3. 실행 시간 5분 이내를 달성한다.
- 산출물:
1. CI 설정 파일
2. 파이프라인 실행 문서

### S1-008 `docker-compose` 로컬 런타임 구성

- 설명: 로컬에서 MCI/ORCH/ESB mock + MQ + Redis를 구동하는 최소 compose를 만든다.
- 수용 기준:
1. `docker compose up`으로 핵심 컴포넌트가 기동된다.
2. 헬스체크 엔드포인트 확인이 가능하다.
3. 종료/재기동 절차가 문서화된다.
- 산출물:
1. `docker-compose.yml`
2. 환경변수 템플릿

### S1-009 로컬 부트스트랩 스크립트/문서 작성

- 설명: 신규 개발자가 30분 내 개발 환경을 띄울 수 있도록 스크립트와 가이드를 제공한다.
- 수용 기준:
1. 초기 설치 명령이 3개 이하로 정리된다.
2. OS별 주의사항(Windows/macOS/Linux)을 기록한다.
3. 트러블슈팅 3건 이상 포함한다.
- 산출물:
1. 부트스트랩 스크립트
2. 개발자 가이드

### S1-010 Sprint 1 통합 스모크 테스트

- 설명: 로컬/CI 환경에서 추적, 오류, 스키마 검증, compose 기동 여부를 통합 점검한다.
- 수용 기준:
1. 스모크 체크리스트 100% 통과
2. 실패 항목 0건 또는 승인된 예외만 존재
3. 결과 리포트가 저장된다.
- 산출물:
1. 스모크 테스트 리포트

### S1-011 Sprint 1 회고 및 Sprint 2 진입 승인

- 설명: Sprint 1 산출물과 리스크를 검토하고 진입 승인한다.
- 수용 기준:
1. 미완료 티켓에 대한 처리계획이 확정된다.
2. Sprint 2 차단 이슈가 0건이거나 대응 계획이 승인된다.
3. 회고 액션 아이템 소유자가 지정된다.
- 산출물:
1. 회고 문서
2. 진입 승인 기록

### S1-012 Sprint 2 착수 준비(티켓 확정)

- 설명: Sprint 2 API MVP 티켓을 확정하고 담당자를 배정한다.
- 수용 기준:
1. Sprint 2 티켓별 AC가 정의된다.
2. 담당/우선순위/의존성이 확정된다.
3. 시작일 기준 즉시 착수 가능 상태가 된다.
- 산출물:
1. Sprint 2 티켓 목록

## 5) Done 기준 (Sprint 1)

1. 계약 테스트가 CI 머지 게이트로 적용됨
2. 로컬 `docker compose` 기동 문서가 검증됨
3. `trace_id`, `error_response`, `schema_validation` 공통 모듈 테스트 통과
4. Sprint 2 착수 승인 완료

## 6) 참조 문서

- [development-plan.md](d:\77.project\2026\003.RT-BUS\docs\development-plan.md)
- [interface-contracts.md](d:\77.project\2026\003.RT-BUS\docs\interface-contracts.md)
- [target-architecture-spec.md](d:\77.project\2026\003.RT-BUS\docs\target-architecture-spec.md)
- [operational-runbook.md](d:\77.project\2026\003.RT-BUS\docs\operational-runbook.md)
