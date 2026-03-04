# RT-BUS 개발 계획 (초안 v1)

## 1) 목표

- 기존 문서(아키텍처, 계약, 런북, 스키마)를 기준으로 RT-BUS 연계 프로그램을 단계적으로 구현한다.
- 1차 목표는 핵심 조회 API 3종(`arrivals`, `route-vehicles`, `fare-estimate`)의 운영 가능한 MVP를 완성하는 것이다.
- 2차 목표는 이벤트 연계(`bus.position.updated`, `dispatch.changed`, `fare.settled`, `integration.failed`)를 안정화하는 것이다.

## 2) 개발 원칙

- KISS: 우선 단일 경로로 동작하는 최소 구현을 만든다.
- YAGNI: 현재 정의된 API/이벤트/운영 시나리오 범위를 넘는 기능은 제외한다.
- DRY: 스키마 검증, 에러 모델, 트레이스 처리는 공통 모듈화한다.
- Schema-First: `schemas/*`를 계약의 소스로 사용하고 코드가 이를 준수하도록 생성/검증한다.

## 3) 범위

포함:

1. API Gateway -> MCI -> Orchestration -> ESB 동기 호출 체인 구현
2. MQ 발행/구독 및 DLQ 처리 구현
3. 표준 오류 모델/재시도/멱등성 정책 구현
4. 추적/로그/메트릭 계측과 운영 알람 기초 구성

제외:

1. 신규 업무 도메인 확장(노선편집, 정산정책관리 등)
2. 분석 대시보드 고도화
3. AI 기반 예측 모델 도입

## 4) 마일스톤 (8주 기준)

| 기간 | 마일스톤 | 산출물 |
|---|---|---|
| 1주차 | 프로젝트 부트스트랩 | 저장소 구조, CI 기본 파이프라인, 공통 라이브러리 |
| 2-3주차 | 동기 API MVP | API 3종 구현, 스키마 검증, 표준 오류 모델 |
| 4-5주차 | 연계/이벤트 통합 | ESB Adapter 3종, 이벤트 4종 발행/소비, DLQ |
| 6주차 | 운영 내재화 | 관측성, 알람 규칙, 온콜 플로우 리허설 |
| 7주차 | 성능/복구 검증 | p95 500ms 검증, 장애격리/재시도 검증, DR 리허설 |
| 8주차 | UAT/릴리즈 | 운영 전환 체크리스트, 배포 승인, Go-Live |

## 5) 워크스트림

1. Core API 스트림: MCI/ORCH API, 응답 조합, 입력 검증
2. Integration 스트림: ESB 라우팅, 외부 Adapter, 재시도/서킷
3. Event 스트림: Topic/Queue/DLQ, 소비자 멱등 처리
4. Platform 스트림: CI/CD, 환경변수/시크릿, 배포 자동화
5. SRE 스트림: 로그/트레이스/메트릭, SLO 알람, 런북 점검
6. QA 스트림: 계약 테스트, 통합 테스트, 성능/복구 테스트

## 6) 스프린트 백로그

### Sprint 1 (부트스트랩)

1. 저장소 기본 구조 확정(`apps`, `services`, `adapters`, `infra`, `tests`)
2. 공통 모듈 구현(`trace_id`, `error_response`, `schema_validation`)
3. `schemas/*` 기반 계약 테스트 파이프라인 구성
4. 로컬 실행 환경(`docker-compose`) 최소 구성
5. 실행 티켓: [sprint-1-tickets.md](d:\77.project\2026\003.RT-BUS\docs\sprint-1-tickets.md)

### Sprint 2 (동기 API MVP)

1. `GET /v1/arrivals` 구현
2. `GET /v1/routes/{route_id}/vehicles` 구현
3. `POST /v1/fares/estimate` 구현 + `Idempotency-Key` 적용
4. 표준 오류 코드/응답 적용

### Sprint 3 (ESB/Adapter)

1. Gov/Map/Payment Adapter 연결
2. 타임아웃/재시도/서킷 정책 적용
3. Canonical Model 변환 모듈 적용
4. 계약 위반 요청 차단 로직 구현

### Sprint 4 (이벤트 통합)

1. 이벤트 4종 발행기 구현
2. 소비자 4종 + DLQ 처리 구현
3. 중복 이벤트 차단(`event_id` + `event_version`) 구현
4. 적체 모니터링 메트릭 노출

### Sprint 5 (운영/안정화)

1. E2E 추적 연동(`trace_id`, `request_id`)
2. 운영 알람 룰 적용
3. 장애 시나리오 3종 리허설
4. 온콜/승인 플로우 리허설

### Sprint 6 (검증/릴리즈)

1. 성능 테스트(p95 500ms 목표) 및 병목 제거
2. DR 리허설 및 복구 절차 검증
3. UAT 결함 수정
4. Canary -> Full 배포

## 7) 테스트 전략

1. Unit: 비즈니스 규칙, 매핑, 재시도 정책
2. Contract: API/Event JSON Schema 검증
3. Integration: Adapter + MQ + 캐시 연동
4. E2E: 핵심 API 3종 사용자 시나리오
5. Chaos/Failure: 외부 API timeout, MQ lag, Redis 장애

## 8) 품질 게이트

1. 모든 PR에서 계약 테스트 통과
2. 핵심 API 3종 통합 테스트 통과
3. 보안 점검(시크릿 하드코딩 0건, 입력 검증 누락 0건)
4. 로그 필수 필드 누락률 0%
5. 릴리즈 전 성능/복구 리포트 승인

## 9) 리스크와 대응

| 리스크 | 영향 | 대응 |
|---|---|---|
| 외부기관 SLA 불안정 | 응답 지연/실패율 증가 | 캐시 폴백, 서킷 오픈, 부분응답 |
| 스키마 변경 전파 지연 | 계약 불일치 | 스키마 버전 정책 + CI 계약 테스트 |
| 이벤트 소비 지연 | 데이터 최신성 저하 | 소비자 오토스케일 + DLQ 운영 |
| 역할/승인 지연 | 복구 지연 | 에스컬레이션 SLA 준수 + 주간 점검 |

## 10) 착수 체크리스트 (바로 실행)

1. 기술 스택 확정(언어/프레임워크/빌드도구)
2. 저장소 초기 구조 생성
3. CI 파이프라인에 스키마 검증/테스트 단계 추가
4. 로컬 개발 환경 구성
5. Sprint 1 티켓 분해 및 담당자 배정

## 11) 참조

- [mci-esb-target-architecture.md](d:\77.project\2026\003.RT-BUS\docs\mci-esb-target-architecture.md)
- [target-architecture-spec.md](d:\77.project\2026\003.RT-BUS\docs\target-architecture-spec.md)
- [system-endpoint-queue-inventory.md](d:\77.project\2026\003.RT-BUS\docs\system-endpoint-queue-inventory.md)
- [interface-contracts.md](d:\77.project\2026\003.RT-BUS\docs\interface-contracts.md)
- [operational-runbook.md](d:\77.project\2026\003.RT-BUS\docs\operational-runbook.md)
- [oncall-escalation-policy.md](d:\77.project\2026\003.RT-BUS\docs\oncall-escalation-policy.md)
