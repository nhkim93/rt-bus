# RT-BUS 문서 인덱스

## 목적

- RT-BUS 연계 아키텍처 설계, 계약, 운영, 의사결정을 추적 가능하게 기록한다.
- 문서 간 중복을 줄이고 책임 경계를 분리한다.

## 문서 목록

- 개요/비교: [mci-esb-target-architecture.md](d:\77.project\2026\003.RT-BUS\docs\mci-esb-target-architecture.md)
- 상세 아키텍처 스펙: [target-architecture-spec.md](d:\77.project\2026\003.RT-BUS\docs\target-architecture-spec.md)
- 개발 계획: [development-plan.md](d:\77.project\2026\003.RT-BUS\docs\development-plan.md)
- 코딩 규칙: [coding-rules.md](d:\77.project\2026\003.RT-BUS\docs\coding-rules.md)
- CI 파이프라인: [ci-pipeline.md](d:\77.project\2026\003.RT-BUS\docs\ci-pipeline.md)
- Sprint 1 티켓: [sprint-1-tickets.md](d:\77.project\2026\003.RT-BUS\docs\sprint-1-tickets.md)
- 시스템/엔드포인트/큐 인벤토리: [system-endpoint-queue-inventory.md](d:\77.project\2026\003.RT-BUS\docs\system-endpoint-queue-inventory.md)
- 인터페이스 계약: [interface-contracts.md](d:\77.project\2026\003.RT-BUS\docs\interface-contracts.md)
- 운영 런북: [operational-runbook.md](d:\77.project\2026\003.RT-BUS\docs\operational-runbook.md)
- 온콜/에스컬레이션 정책: [oncall-escalation-policy.md](d:\77.project\2026\003.RT-BUS\docs\oncall-escalation-policy.md)
- 아키텍처 결정 로그(ADR): [architecture-decision-log.md](d:\77.project\2026\003.RT-BUS\docs\architecture-decision-log.md)
- 작업 이력: [work-log.md](d:\77.project\2026\003.RT-BUS\docs\work-log.md)

## 스키마 목록

- API 스키마: `schemas/api`
- 이벤트 스키마: `schemas/events`
- 내부 Canonical 스키마: `schemas/internal`

## 읽는 순서

1. `mci-esb-target-architecture.md`
2. `development-plan.md`
3. `coding-rules.md`
4. `ci-pipeline.md`
5. `sprint-1-tickets.md`
6. `system-endpoint-queue-inventory.md`
7. `target-architecture-spec.md`
8. `interface-contracts.md`
9. `operational-runbook.md`
10. `oncall-escalation-policy.md`
11. `architecture-decision-log.md`
12. `work-log.md`

## 기록 규칙

- 아키텍처 구조/책임 변경은 `architecture-decision-log.md`에 ADR로 남긴다.
- API/이벤트 스키마 변경은 `interface-contracts.md`와 `schemas/*`를 함께 수정한다.
- 장애 대응 정책 변경은 `operational-runbook.md`와 `oncall-escalation-policy.md`에 동시에 반영한다.
- 모든 문서 작업은 `work-log.md`에 날짜, 변경 파일, 변경 이유를 기록한다.
