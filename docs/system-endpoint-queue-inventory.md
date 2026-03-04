# RT-BUS 시스템/엔드포인트/큐 인벤토리

## 1) 문서 목적

- RT-BUS 연계 구성의 실배치 식별자(시스템명, 엔드포인트, 큐명)를 단일 기준으로 관리한다.
- 운영/개발/테스트 환경 간 명명 규칙과 차이를 명확히 한다.

## 2) 환경 식별자

| 환경 | 코드 | 설명 |
|---|---|---|
| Development | `dev` | 개발자 통합 테스트 |
| Staging | `stg` | 릴리즈 사전 검증 |
| Production | `prd` | 운영 서비스 |

## 3) 시스템 식별자(운영 기준)

| 레이어 | 시스템 ID | 설명 |
|---|---|---|
| Gateway | `rtbus-api-gw-prd` | 외부 채널 진입 게이트웨이 |
| MCI | `rtbus-mci-prd` | 채널 표준화/정규화 |
| Orchestration | `rtbus-orch-prd` | 유스케이스 조합 |
| ESB | `rtbus-esb-prd` | 내부/외부 연계 중재 |
| MQ | `rtbus-mq-prd` | 이벤트 브로커 |
| Observability | `rtbus-obs-prd` | 로그/메트릭/트레이스 |

## 4) API 엔드포인트

### 4.1 외부 공개(채널)

| 용도 | URL |
|---|---|
| 공용 API Base | `https://api.rt-bus.kr` |
| 파트너 API Base | `https://partner-api.rt-bus.kr` |

### 4.2 내부 서비스 간

| 구간 | URL |
|---|---|
| Gateway -> MCI | `https://mci.prd.rt-bus.internal` |
| MCI -> Orchestration | `https://orch.prd.rt-bus.internal` |
| Orchestration -> ESB | `https://esb.prd.rt-bus.internal` |
| ESB -> Gov Adapter | `https://adapter-gov.prd.rt-bus.internal` |
| ESB -> Map Adapter | `https://adapter-map.prd.rt-bus.internal` |
| ESB -> Payment Adapter | `https://adapter-pay.prd.rt-bus.internal` |

## 5) 이벤트 토픽/큐 규칙

명명 규칙:

- Topic: `rtbus.{env}.{domain}.{event}.v{major}`
- Queue: `q.rtbus.{env}.{consumer}.{event}.v{major}`
- DLQ: `dlq.rtbus.{env}.{consumer}.{event}.v{major}`

운영 토픽:

| 이벤트 | Topic |
|---|---|
| `bus.position.updated` | `rtbus.prd.bus.position.updated.v1` |
| `dispatch.changed` | `rtbus.prd.dispatch.changed.v1` |
| `fare.settled` | `rtbus.prd.fare.settled.v1` |
| `integration.failed` | `rtbus.prd.integration.failed.v1` |

운영 큐:

| 소비자 | Queue | DLQ |
|---|---|---|
| Arrival Projection | `q.rtbus.prd.arrival-proj.bus.position.updated.v1` | `dlq.rtbus.prd.arrival-proj.bus.position.updated.v1` |
| Dispatch Sync | `q.rtbus.prd.dispatch-sync.dispatch.changed.v1` | `dlq.rtbus.prd.dispatch-sync.dispatch.changed.v1` |
| Settlement Ledger | `q.rtbus.prd.settlement.fare.settled.v1` | `dlq.rtbus.prd.settlement.fare.settled.v1` |
| Integration Monitor | `q.rtbus.prd.monitor.integration.failed.v1` | `dlq.rtbus.prd.monitor.integration.failed.v1` |

## 6) 서비스별 운영 포트

| 서비스 | 포트 | 프로토콜 |
|---|---:|---|
| API Gateway | 443 | HTTPS |
| MCI | 8443 | HTTPS |
| Orchestration | 8443 | HTTPS/gRPC |
| ESB | 8443 | HTTPS |
| MQ | 9092 | TLS Kafka |
| Redis | 6379 | TLS Redis |

## 7) 변경 관리 규칙

- 엔드포인트/큐 변경 시 `interface-contracts.md`, `target-architecture-spec.md`, `operational-runbook.md`를 동시에 갱신한다.
- Major 버전 변경(v1 -> v2)은 병행 운영 기간(최소 2주)을 둔다.
- 토픽 삭제는 소비자 0건 검증 후 승인 플로우를 거쳐 수행한다.
