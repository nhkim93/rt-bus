import unittest

from services.common.schema_validation import validate_payload


class ContractSchemaTests(unittest.TestCase):
  def test_api_arrivals_response_v1(self) -> None:
    payload = {
      "trace_id": "a7d08c2a-13b3-4b2f-a4ee-4fd736cc2dcf",
      "request_id": "req-20260304-000001",
      "stop_id": "STP-1023",
      "arrivals": [
        {
          "route_id": "R-100",
          "vehicle_id": "BUS-0312",
          "eta_sec": 245,
          "occupancy_level": "MEDIUM",
          "last_updated_at": "2026-03-04T10:20:30Z",
        },
      ],
    }
    validate_payload(payload, "api", "arrivals-response.v1.json")

  def test_api_route_vehicles_response_v1(self) -> None:
    payload = {
      "trace_id": "58cc7412-9f1a-4b56-9192-8de08087a6ea",
      "route_id": "R-100",
      "vehicles": [
        {
          "vehicle_id": "BUS-0312",
          "lat": 37.5665,
          "lon": 126.978,
          "speed_kph": 31.5,
          "updated_at": "2026-03-04T10:20:30Z",
        },
      ],
    }
    validate_payload(payload, "api", "route-vehicles-response.v1.json")

  def test_api_fare_estimate_request_v1(self) -> None:
    payload = {
      "trace_id": "880f4d6f-f8fe-4fc9-baf2-3316f2248d21",
      "card_type": "ADULT",
      "boarding_stop_id": "STP-1023",
      "alighting_stop_id": "STP-2121",
      "transfer_count": 1,
    }
    validate_payload(payload, "api", "fare-estimate-request.v1.json")

  def test_api_fare_estimate_response_v1(self) -> None:
    payload = {
      "trace_id": "880f4d6f-f8fe-4fc9-baf2-3316f2248d21",
      "estimated_fare": 1450,
      "currency": "KRW",
      "calculated_at": "2026-03-04T10:20:30Z",
    }
    validate_payload(payload, "api", "fare-estimate-response.v1.json")

  def test_api_error_response_v1(self) -> None:
    payload = {
      "trace_id": "f66db4a4-300a-4c15-80dd-4ca96ac3cb1f",
      "error": {
        "http_status": 504,
        "code": "EXT_TIMEOUT",
        "message": "External traffic API timeout",
        "retryable": True,
      },
    }
    validate_payload(payload, "api", "error-response.v1.json")

  def test_event_bus_position_updated_v1(self) -> None:
    payload = {
      "event_type": "bus.position.updated",
      "event_version": "1.0.0",
      "event_id": "evt-20260304-000001",
      "occurred_at": "2026-03-04T10:20:30Z",
      "trace_id": "a7d08c2a-13b3-4b2f-a4ee-4fd736cc2dcf",
      "payload": {
        "vehicle_id": "BUS-0312",
        "route_id": "R-100",
        "lat": 37.5665,
        "lon": 126.978,
        "speed_kph": 31.5,
      },
    }
    validate_payload(payload, "events", "bus-position-updated.v1.json")

  def test_event_dispatch_changed_v1(self) -> None:
    payload = {
      "event_type": "dispatch.changed",
      "event_version": "1.0.0",
      "event_id": "evt-20260304-000002",
      "occurred_at": "2026-03-04T10:22:10Z",
      "trace_id": "c6c46e1f-b0df-4d58-90fd-f5ff9dff89d0",
      "payload": {
        "route_id": "R-100",
        "change_type": "HEADWAY_ADJUST",
        "effective_at": "2026-03-04T10:30:00Z",
      },
    }
    validate_payload(payload, "events", "dispatch-changed.v1.json")

  def test_event_fare_settled_v1(self) -> None:
    payload = {
      "event_type": "fare.settled",
      "event_version": "1.0.0",
      "event_id": "evt-20260304-000003",
      "occurred_at": "2026-03-04T10:24:20Z",
      "trace_id": "07048c2b-4f0e-4895-a4d4-900666f8f1ed",
      "payload": {
        "settlement_id": "SET-20260304-0001",
        "amount": 1450,
        "currency": "KRW",
        "status": "SUCCESS",
      },
    }
    validate_payload(payload, "events", "fare-settled.v1.json")

  def test_event_integration_failed_v1(self) -> None:
    payload = {
      "event_type": "integration.failed",
      "event_version": "1.0.0",
      "event_id": "evt-20260304-000004",
      "occurred_at": "2026-03-04T10:25:50Z",
      "trace_id": "f66db4a4-300a-4c15-80dd-4ca96ac3cb1f",
      "payload": {
        "target_system": "MAP_API",
        "error_code": "EXT_TIMEOUT",
        "retry_count": 2,
        "final_status": "DLQ",
      },
    }
    validate_payload(payload, "events", "integration-failed.v1.json")

  def test_internal_canonical_arrival_query_v1(self) -> None:
    payload = {
      "schema_version": "1.0.0",
      "message_type": "ArrivalQuery",
      "trace_id": "a7d08c2a-13b3-4b2f-a4ee-4fd736cc2dcf",
      "request_id": "req-20260304-000001",
      "channel": {
        "channel_id": "MOBILE",
        "user_id": "usr-1001",
      },
      "payload": {
        "stop_id": "STP-1023",
        "route_id": "R-100",
      },
      "meta": {
        "requested_at": "2026-03-04T10:20:30Z",
        "timeout_ms": 1500,
      },
    }
    validate_payload(payload, "internal", "canonical-arrival-query.v1.json")


if __name__ == "__main__":
  unittest.main()
