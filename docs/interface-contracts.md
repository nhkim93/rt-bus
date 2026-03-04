# RT-BUS 인터페이스 계약서

## 1) 목적

- MCI, Orchestration, ESB 간 계약을 명확히 하여 연계 변경 시 회귀를 줄인다.
- 채널 API, 내부 Canonical Model, 이벤트 스키마를 단일 문서로 관리한다.

## 2) 운영 기준 엔드포인트

- Public API Base: `https://api.rt-bus.kr`
- Partner API Base: `https://partner-api.rt-bus.kr`
- Internal MCI: `https://mci.prd.rt-bus.internal`
- Internal Orchestration: `https://orch.prd.rt-bus.internal`
- Internal ESB: `https://esb.prd.rt-bus.internal`
- 참조: [system-endpoint-queue-inventory.md](d:\77.project\2026\003.RT-BUS\docs\system-endpoint-queue-inventory.md)

## 3) 공통 규약

- 문자 인코딩: UTF-8
- 시간 형식: ISO-8601 UTC (`2026-03-04T10:20:30Z`)
- 추적 키: `trace_id`, `request_id` 필수
- 멱등성: 결제/정산성 API는 `Idempotency-Key` 헤더 필수
- API 버전: URL 버전(`/v1`) + 스키마 버전(`schema_version`)

## 4) 채널 공개 API (Channel -> MCI)

### 4.1 실시간 도착 조회

- Method: `GET`
- URL: `https://api.rt-bus.kr/v1/arrivals`
- Query:
  - `stop_id` (string, required)
  - `route_id` (string, optional)
- Response Schema: `schemas/api/arrivals-response.v1.json`

응답 예시:

```json
{
  "trace_id": "a7d08c2a-13b3-4b2f-a4ee-4fd736cc2dcf",
  "request_id": "req-20260304-000001",
  "stop_id": "STP-1023",
  "arrivals": [
    {
      "route_id": "R-100",
      "vehicle_id": "BUS-0312",
      "eta_sec": 245,
      "occupancy_level": "MEDIUM",
      "last_updated_at": "2026-03-04T10:20:30Z"
    }
  ]
}
```

### 4.2 차량 위치 조회

- Method: `GET`
- URL: `https://api.rt-bus.kr/v1/routes/{route_id}/vehicles`
- Response Schema: `schemas/api/route-vehicles-response.v1.json`

응답 예시:

```json
{
  "trace_id": "58cc7412-9f1a-4b56-9192-8de08087a6ea",
  "route_id": "R-100",
  "vehicles": [
    {
      "vehicle_id": "BUS-0312",
      "lat": 37.5665,
      "lon": 126.978,
      "speed_kph": 31.5,
      "updated_at": "2026-03-04T10:20:30Z"
    }
  ]
}
```

### 4.3 요금 예상 조회

- Method: `POST`
- URL: `https://api.rt-bus.kr/v1/fares/estimate`
- Header: `Idempotency-Key` required
- Request Schema: `schemas/api/fare-estimate-request.v1.json`
- Response Schema: `schemas/api/fare-estimate-response.v1.json`

요청 예시:

```json
{
  "trace_id": "880f4d6f-f8fe-4fc9-baf2-3316f2248d21",
  "card_type": "ADULT",
  "boarding_stop_id": "STP-1023",
  "alighting_stop_id": "STP-2121",
  "transfer_count": 1
}
```

응답 예시:

```json
{
  "trace_id": "880f4d6f-f8fe-4fc9-baf2-3316f2248d21",
  "estimated_fare": 1450,
  "currency": "KRW",
  "calculated_at": "2026-03-04T10:20:30Z"
}
```

## 5) 내부 Canonical Model (Orchestration -> ESB)

- Schema: `schemas/internal/canonical-arrival-query.v1.json`

```json
{
  "schema_version": "1.0.0",
  "message_type": "ArrivalQuery",
  "trace_id": "string",
  "request_id": "string",
  "channel": {
    "channel_id": "MOBILE",
    "user_id": "optional-string"
  },
  "payload": {
    "stop_id": "string",
    "route_id": "optional-string"
  },
  "meta": {
    "requested_at": "2026-03-04T10:20:30Z",
    "timeout_ms": 1500
  }
}
```

## 6) 이벤트 계약 (ESB <-> MQ)

토픽 매핑:

| 이벤트 | Topic | Schema |
|---|---|---|
| `bus.position.updated` | `rtbus.prd.bus.position.updated.v1` | `schemas/events/bus-position-updated.v1.json` |
| `dispatch.changed` | `rtbus.prd.dispatch.changed.v1` | `schemas/events/dispatch-changed.v1.json` |
| `fare.settled` | `rtbus.prd.fare.settled.v1` | `schemas/events/fare-settled.v1.json` |
| `integration.failed` | `rtbus.prd.integration.failed.v1` | `schemas/events/integration-failed.v1.json` |

## 7) 표준 오류 모델

- Schema: `schemas/api/error-response.v1.json`

```json
{
  "trace_id": "f66db4a4-300a-4c15-80dd-4ca96ac3cb1f",
  "error": {
    "http_status": 504,
    "code": "EXT_TIMEOUT",
    "message": "External traffic API timeout",
    "retryable": true
  }
}
```

오류 코드 표준:

| 코드 | 의미 | 재시도 |
|---|---|---|
| `VALIDATION_ERROR` | 입력 스키마/필드 오류 | N |
| `UNAUTHORIZED` | 인증 실패 | N |
| `FORBIDDEN` | 인가 실패 | N |
| `NOT_FOUND` | 조회 대상 없음 | N |
| `EXT_TIMEOUT` | 외부 연계 타임아웃 | Y |
| `EXT_UNAVAILABLE` | 외부 연계 불가용 | Y |
| `INTERNAL_ERROR` | 내부 처리 오류 | Y |

## 8) 재시도/멱등성 규칙

- 동기 호출 재시도: 네트워크 오류/타임아웃에 한해 지수백오프(100ms, 300ms)
- 이벤트 소비 재시도: 최대 5회, 실패 시 DLQ 이동
- 멱등성 보관 기간: 24시간
- 중복 이벤트 처리 기준: `event_id` + `event_version`

## 9) 계약 테스트 최소 항목

1. `trace_id` 누락 요청 차단
2. 스키마 버전 불일치 요청 거부
3. `EXT_TIMEOUT` 발생 시 부분 응답 또는 표준 오류 반환
4. 동일 `Idempotency-Key` 중복 요청 시 동일 결과 반환
5. Topic-Event 스키마 불일치 시 소비 차단 및 DLQ 적재
