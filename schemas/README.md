# RT-BUS JSON Schema 인덱스

## API

- `api/arrivals-response.v1.json`
- `api/route-vehicles-response.v1.json`
- `api/fare-estimate-request.v1.json`
- `api/fare-estimate-response.v1.json`
- `api/error-response.v1.json`

## Internal

- `internal/canonical-arrival-query.v1.json`

## Events

- `events/bus-position-updated.v1.json`
- `events/dispatch-changed.v1.json`
- `events/fare-settled.v1.json`
- `events/integration-failed.v1.json`

## 버전 규칙

- 비호환 변경: `v1` -> `v2`
- 호환 추가: 파일 유지 + `schema_version` minor 증가
- 계약 문서(`docs/interface-contracts.md`)와 항상 동기화
