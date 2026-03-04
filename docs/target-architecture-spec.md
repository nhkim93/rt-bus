# RT-BUS 목표 아키텍처 상세 스펙

## 1) 범위

- 채널 요청이 코어 시스템/외부기관으로 연계되는 경로를 MCI + ESB 구조로 표준화한다.
- 본 문서는 배포 구조, 성능 예산, 장애 복구, 보안 통제를 정의한다.
- 실구성 엔드포인트/큐명은 [system-endpoint-queue-inventory.md](d:\77.project\2026\003.RT-BUS\docs\system-endpoint-queue-inventory.md) 기준을 따른다.

## 2) 배포 토폴로지

```mermaid
flowchart TB
  subgraph INET[Internet/VPN]
    CH1[Web]
    CH2[Mobile]
    CH3[Partner API]
  end

  subgraph DMZ[DMZ Zone]
    GW1[rtbus-api-gw-prd-a]
    GW2[rtbus-api-gw-prd-b]
    WAF[WAF]
  end

  subgraph APP[Application Zone]
    MCI1[rtbus-mci-prd-a]
    MCI2[rtbus-mci-prd-b]
    OR1[rtbus-orch-prd-a]
    OR2[rtbus-orch-prd-b]
    ESB1[rtbus-esb-prd-a]
    ESB2[rtbus-esb-prd-b]
  end

  subgraph DATA[Data/Infra Zone]
    MQ[(rtbus-mq-prd)]
    CFG[(Config/Secrets)]
    OBS[(rtbus-obs-prd)]
    CACHE[(Redis Cache)]
  end

  subgraph CORE[Core/Legacy Zone]
    BUS[bus-ops-core]
    FARE[fare-core]
    CRM[crm-core]
    LEG[legacy-mainframe]
  end

  subgraph EXT[External Providers]
    GOV[gov-openapi]
    MAP[traffic-map-api]
    PAY[payment-gateway]
  end

  CH1 --> WAF --> GW1
  CH2 --> WAF --> GW2
  CH3 --> WAF --> GW1
  GW1 --> MCI1
  GW2 --> MCI2
  MCI1 --> OR1
  MCI2 --> OR2
  OR1 --> ESB1
  OR2 --> ESB2
  ESB1 --> BUS
  ESB1 --> FARE
  ESB2 --> CRM
  ESB2 --> LEG
  ESB1 --> GOV
  ESB1 --> MAP
  ESB2 --> PAY
  ESB1 <--> MQ
  ESB2 <--> MQ
  MCI1 --> OBS
  MCI2 --> OBS
  OR1 --> OBS
  OR2 --> OBS
  ESB1 --> OBS
  ESB2 --> OBS
  MCI1 --> CACHE
  MCI2 --> CACHE
  GW1 --> CFG
  GW2 --> CFG
  MCI1 --> CFG
  MCI2 --> CFG
  OR1 --> CFG
  OR2 --> CFG
  ESB1 --> CFG
  ESB2 --> CFG
```

## 3) 운영 엔드포인트/토픽 매핑

| 구간 | 운영값 |
|---|---|
| Public API Base | `https://api.rt-bus.kr` |
| Partner API Base | `https://partner-api.rt-bus.kr` |
| MCI Internal | `https://mci.prd.rt-bus.internal` |
| Orchestration Internal | `https://orch.prd.rt-bus.internal` |
| ESB Internal | `https://esb.prd.rt-bus.internal` |
| Position Event Topic | `rtbus.prd.bus.position.updated.v1` |
| Dispatch Event Topic | `rtbus.prd.dispatch.changed.v1` |
| Fare Settled Topic | `rtbus.prd.fare.settled.v1` |
| Integration Failed Topic | `rtbus.prd.integration.failed.v1` |

## 4) 컴포넌트별 런타임 정책

| 컴포넌트 | 최소 인스턴스 | 오토스케일 기준 | 상태 저장 |
|---|---:|---|---|
| API Gateway | 2 | CPU 60% 또는 RPS 2,000 초과 | Stateless |
| MCI | 2 | CPU 65% 또는 지연 p95 250ms 초과 | Stateless |
| Orchestration | 2 | CPU 65% 또는 큐 대기 500건 초과 | Stateless |
| ESB | 2 | CPU 70% 또는 연계 대기 1,000건 초과 | Stateless + Adapter 캐시 |
| MQ Broker | 3 | 브로커 디스크 70% 초과 시 확장 | Stateful |
| Redis Cache | 2 (Sentinel) | 메모리 70% 초과 시 스케일업 | Stateful |

## 5) 성능 예산(End-to-End)

| 구간 | 예산(ms) | 비고 |
|---|---:|---|
| API Gateway | 20 | 인증/기본 필터 |
| MCI | 60 | 요청 정규화, 채널 정책 |
| Orchestration | 120 | 병렬 조합/응답 모델 변환 |
| ESB 중재 | 100 | 매핑/라우팅/정책 검사 |
| 코어/외부 호출 | 180 | 백엔드 처리 시간 |
| 총합(p95) | 480 | 목표 500ms 이하 |

## 6) 장애 격리 및 복구 전략

| 실패 지점 | 보호 패턴 | 기준 | 복구 동작 |
|---|---|---|---|
| 외부 API 타임아웃 | Timeout + Retry(최대 2회) | 2초 초과 | 부분 응답 + 캐시 대체 |
| 외부 API 연쇄 실패 | Circuit Breaker | 실패율 50%/30초 | 60초 오픈 후 Half-Open |
| ESB 특정 Adapter 장애 | Bulkhead | Adapter별 스레드풀 분리 | 장애 Adapter만 격리 |
| MQ 소비 지연 | DLQ + 소비자 수평확장 | Lag 10,000건 초과 | DLQ 적재 후 재처리 |
| 캐시 장애 | Fallback to Source | Redis 불가용 | 소스 조회로 우회 |

## 7) DR/BCP 기준

- RTO: 30분 이내
- RPO: 5분 이내
- DR 구성: 타 리전에 MQ 미러링 + 설정 저장소 복제
- 전환 절차:
1. 장애 선언과 Change Freeze
2. 게이트웨이 트래픽 DR 라우팅 전환
3. MCI/ORCH/ESB 순서 기동
4. MQ backlog와 동기화 상태 점검
5. 정상화 후 원복 계획 수립

## 8) 보안 통제

| 통제 항목 | 적용 지점 | 정책 |
|---|---|---|
| TLS 1.2+ | 외부/내부 트래픽 | 구간 암호화 강제 |
| 입력 검증 | API Gateway, MCI | 스키마 검증 실패 시 즉시 차단 |
| 인증/인가 | API Gateway | OAuth2/JWT, 채널별 scope |
| 비밀정보 관리 | 전 컴포넌트 | Secrets Manager 사용, 하드코딩 금지 |
| 민감정보 마스킹 | 로그 파이프라인 | 주민번호/카드번호 마스킹 |
| 감사 로그 | ESB, 결제 연계 | 1년 보관, 위변조 방지 |

## 9) 배포/릴리즈 규칙

- 전략: Blue-Green 또는 Canary(10% -> 50% -> 100%)
- 순서: Gateway -> MCI -> Orchestration -> ESB -> Adapter
- 차단 조건:
1. 오류율 2% 초과
2. p95 700ms 초과가 10분 지속
3. 결제/정산 API 실패율 1% 초과
- 승인 플로우: [oncall-escalation-policy.md](d:\77.project\2026\003.RT-BUS\docs\oncall-escalation-policy.md) 기준

## 10) 수용 기준(Definition of Done)

- E2E 추적에서 `trace_id` 누락률 0%
- 핵심 API 3종(`arrivals`, `vehicle-location`, `fare-estimate`) p95 500ms 이하
- 외부기관 장애 시 부분응답/폴백 동작 검증 완료
- DR 리허설 분기 1회 이상 완료
