# MCI vs ESB 비교 및 목표 아키텍처 (RT-BUS 기준)

## 1) MCI와 ESB 비교

> MCI는 조직마다 용어가 다를 수 있으나, 본 문서에서는 `Multi Channel Integration` 기준으로 정의한다.

| 항목 | MCI | ESB |
|---|---|---|
| 의미 | 다채널 통합 허브 | 엔터프라이즈 서비스 버스 |
| 주 목적 | 채널 요청 표준화 및 업무계 연계 최적화 | 전사 시스템 간 서비스 통합/중재/재사용 |
| 통합 대상 | 웹/모바일/ATM/콜센터 등 채널 | ERP/CRM/레거시/외부기관/DB/API 등 전사 시스템 |
| 중심 관점 | 채널 중심 (Front 연계) | 서비스 중심 (Back/전사 연계) |
| 대표 기능 | 전문/포맷 변환, 라우팅, 인증/세션 연계, 트래픽 제어 | 프로토콜/메시지 변환, 서비스 라우팅, 가상화, 정책/거버넌스 |
| 메시지 패턴 | 동기 요청/응답 중심 | 동기 + 비동기(큐/이벤트) 혼합 |
| 기대 효과 | 채널 개발 생산성, 응답 일관성, 트래픽 안정성 | 결합도 감소, 재사용성 강화, 변경 대응력 향상 |
| 리스크 | 전사 통합까지 확장 시 한계 | 과도한 중앙집중 시 병목/복잡도 증가 |

## 2) 목표 아키텍처 (MCI + ESB 병행)

### 2.0 문서 경계

- 본 문서는 개념 비교와 목표 구조의 상위 설계를 다룬다.
- 상세 구현 계약은 [interface-contracts.md](d:\77.project\2026\003.RT-BUS\docs\interface-contracts.md)에서 관리한다.
- 배포/DR/성능 예산은 [target-architecture-spec.md](d:\77.project\2026\003.RT-BUS\docs\target-architecture-spec.md)에서 관리한다.
- 운영 대응은 [operational-runbook.md](d:\77.project\2026\003.RT-BUS\docs\operational-runbook.md)에서 관리한다.

### 2.1 아키텍처 다이어그램

```mermaid
flowchart LR
  subgraph CH[Channel Layer]
    WEB[Web]
    APP[Mobile App]
    KIOSK[Kiosk/External Channel]
  end

  APIGW[API Gateway\n(TLS, WAF, Rate Limit)]
  MCI[MCI\n(Channel Standardization)]
  ORCH[Orchestration Service\n(BFF/Use-case)]
  ESB[ESB\n(Integration Mediation)]

  subgraph CORE[Core Systems]
    BUS[Bus Operation/Dispatch]
    FARE[Fare/Settlement]
    CRM[CRM]
    LEGACY[Legacy DB/Mainframe]
  end

  subgraph EXT[External Systems]
    GOV[Gov/Open API]
    MAP[Map/Traffic API]
    PAY[Payment Gateway]
  end

  MQ[(Event Bus / MQ)]
  OBS[Observability\n(Log/Trace/Metrics)]

  WEB --> APIGW
  APP --> APIGW
  KIOSK --> APIGW

  APIGW --> MCI
  MCI --> ORCH
  ORCH --> ESB

  ESB --> BUS
  ESB --> FARE
  ESB --> CRM
  ESB --> LEGACY
  ESB --> GOV
  ESB --> MAP
  ESB --> PAY

  ESB <--> MQ
  MCI --> OBS
  ORCH --> OBS
  ESB --> OBS
```

### 2.2 계층별 역할

| 계층/컴포넌트 | 책임 |
|---|---|
| API Gateway | 보안(TLS/WAF), 인증 토큰 검증, 채널별 Rate Limit |
| MCI | 채널별 요청 정규화, 공통 에러 포맷, 채널 정책 적용 |
| Orchestration Service | 업무 유스케이스 단위 조합(예: 도착조회+혼잡도), 응답 View 모델 구성 |
| ESB | 시스템 간 프로토콜/데이터 변환, 라우팅, 정책/감사, 서비스 가상화 |
| MQ/Event Bus | 비동기 이벤트 처리(배차변경, 정산완료, 장애알림) |
| Observability | 분산추적, 통합 로그, SLI/SLO 모니터링 |

### 2.2.1 책임 경계 (중복 방지)

- API Gateway는 인증/보안/기본 트래픽 제어만 수행하고 업무 조합은 하지 않는다.
- MCI는 채널 표준화에 집중하고, 코어 시스템 직접 호출은 금지한다.
- Orchestration Service는 유스케이스 조합만 수행하고 프로토콜 중재는 하지 않는다.
- ESB는 시스템 연계 중재만 수행하고 채널별 화면 모델 생성은 하지 않는다.
- 외부기관 연계 장애의 격리는 ESB+MQ 레이어에서 우선 처리한다.

### 2.3 대표 트랜잭션 흐름 (실시간 도착 정보 조회)

1. 모바일 앱 요청이 API Gateway로 유입된다.
2. MCI가 채널 요청을 표준 DTO로 변환하고 인증 컨텍스트를 부여한다.
3. Orchestration Service가 `도착예측`, `교통상황`, `운행상태` 조회를 병렬 호출한다.
4. ESB가 내부/외부 시스템 프로토콜을 중재하고 응답을 표준 스키마로 통합한다.
5. Orchestration Service가 화면 친화형 응답 모델로 조합해 반환한다.
6. MCI가 채널 공통 응답 규격으로 최종 전달한다.

### 2.4 인터페이스 원칙

- 채널↔MCI: REST/JSON (버전: `/v1`, `/v2`)
- MCI↔Orchestration: gRPC 또는 REST (내부 표준 중 1개로 고정)
- Orchestration↔ESB: Canonical Model 기반 계약
- ESB↔레거시: Adapter 패턴 (파일, DB, SOAP, 전용 전문 등)
- 비동기 이벤트: `event_type`, `occurred_at`, `trace_id` 필수
- 공통 상관관계 키: `trace_id`, `request_id`, `channel_id`
- 오류 모델: HTTP 상태코드 + 표준 비즈니스 에러코드 병행
- 멱등성 키: 결제/정산/예약성 트랜잭션에는 `idempotency_key` 필수

### 2.5 비기능 요구사항 (초안)

- 가용성: MCI/ESB 이중화(Active-Active), 무중단 배포
- 성능: 주요 조회 API p95 500ms 이하
- 보안: 외부 입력 검증, 민감정보 마스킹, 감사 로그 1년 이상 보관
- 운영: Trace ID 단위 E2E 추적, 장애 전파 차단(Circuit Breaker)

### 2.5.1 관측성 기본 지표

- 가용성: 성공률(2xx/총요청), 오류율(5xx/총요청)
- 성능: p50/p95/p99 응답시간, 백엔드별 호출시간 분해
- 안정성: 타임아웃율, 재시도율, 서킷오픈율, DLQ 적재량
- 품질: 스키마 검증 실패율, 중복 이벤트율

### 2.6 단계별 도입 로드맵

1. 1단계: 채널 공통 규격 수립 + MCI 우선 도입
2. 2단계: 핵심 업무 시스템 연계를 ESB로 이관
3. 3단계: 비동기 이벤트 분리(MQ), 장애격리 고도화
4. 4단계: 서비스 카탈로그/버전/정책 기반 거버넌스 정착

## 3) 권장 결론

- 채널 변화가 잦고 트래픽이 큰 환경에서는 `MCI`를 채널 관문으로 둔다.
- 시스템 통합 복잡도가 높은 환경에서는 `ESB`를 전사 연계 허브로 둔다.
- 대규모 환경의 목표 구조는 `MCI + ESB` 병행이며, 책임 경계를 명확히 분리한다.

## 4) 참조 문서

- [README.md](d:\77.project\2026\003.RT-BUS\docs\README.md)
- [target-architecture-spec.md](d:\77.project\2026\003.RT-BUS\docs\target-architecture-spec.md)
- [system-endpoint-queue-inventory.md](d:\77.project\2026\003.RT-BUS\docs\system-endpoint-queue-inventory.md)
- [interface-contracts.md](d:\77.project\2026\003.RT-BUS\docs\interface-contracts.md)
- [operational-runbook.md](d:\77.project\2026\003.RT-BUS\docs\operational-runbook.md)
- [oncall-escalation-policy.md](d:\77.project\2026\003.RT-BUS\docs\oncall-escalation-policy.md)
- [architecture-decision-log.md](d:\77.project\2026\003.RT-BUS\docs\architecture-decision-log.md)
- [work-log.md](d:\77.project\2026\003.RT-BUS\docs\work-log.md)
