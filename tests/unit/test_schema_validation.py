import unittest

from services.common.schema_validation import (
  SchemaValidationError,
  validate_payload,
  validate_payload_and_build_error,
)
from services.common.trace_context import RequestContext


class SchemaValidationTests(unittest.TestCase):
  def setUp(self) -> None:
    self.context = RequestContext(
      trace_id="trace-fixed-003",
      request_id="request-fixed-003",
    )

  def test_validate_payload_success_for_api_schema(self) -> None:
    payload = {
      "trace_id": "trace-fixed-003",
      "card_type": "ADULT",
      "boarding_stop_id": "STP-1000",
      "alighting_stop_id": "STP-2000",
      "transfer_count": 1,
    }

    validate_payload(
      payload=payload,
      schema_domain="api",
      schema_name="fare-estimate-request.v1.json",
    )

  def test_validate_payload_success_for_events_schema(self) -> None:
    payload = {
      "event_type": "dispatch.changed",
      "event_version": "1.0.0",
      "event_id": "evt-100",
      "occurred_at": "2026-03-04T10:22:10Z",
      "trace_id": "trace-fixed-003",
      "payload": {
        "route_id": "R-100",
        "change_type": "HEADWAY_ADJUST",
        "effective_at": "2026-03-04T10:30:00Z",
      },
    }

    validate_payload(
      payload=payload,
      schema_domain="events",
      schema_name="dispatch-changed.v1.json",
    )

  def test_validate_payload_success_for_internal_schema(self) -> None:
    payload = {
      "schema_version": "1.0.0",
      "message_type": "ArrivalQuery",
      "trace_id": "trace-fixed-003",
      "request_id": "req-fixed-003",
      "channel": {
        "channel_id": "MOBILE",
      },
      "payload": {
        "stop_id": "STP-1023",
      },
      "meta": {
        "requested_at": "2026-03-04T10:20:30Z",
        "timeout_ms": 1500,
      },
    }

    validate_payload(
      payload=payload,
      schema_domain="internal",
      schema_name="canonical-arrival-query.v1.json",
    )

  def test_validate_payload_missing_required_raises_validation_error(self) -> None:
    payload = {
      "trace_id": "trace-fixed-003",
      "card_type": "ADULT",
      "boarding_stop_id": "STP-1000",
      "transfer_count": 1,
    }

    with self.assertRaises(SchemaValidationError):
      validate_payload(
        payload=payload,
        schema_domain="api",
        schema_name="fare-estimate-request.v1.json",
      )

  def test_validate_payload_enum_mismatch_returns_standard_error(self) -> None:
    payload = {
      "trace_id": "trace-fixed-003",
      "card_type": "VIP",
      "boarding_stop_id": "STP-1000",
      "alighting_stop_id": "STP-2000",
      "transfer_count": 1,
    }

    error_payload = validate_payload_and_build_error(
      context=self.context,
      payload=payload,
      schema_domain="api",
      schema_name="fare-estimate-request.v1.json",
    )

    self.assertIsNotNone(error_payload)
    self.assertEqual("trace-fixed-003", error_payload["trace_id"])
    self.assertEqual(400, error_payload["error"]["http_status"])
    self.assertEqual("VALIDATION_ERROR", error_payload["error"]["code"])
    self.assertFalse(error_payload["error"]["retryable"])

  def test_validate_payload_additional_property_returns_standard_error(self) -> None:
    payload = {
      "trace_id": "trace-fixed-003",
      "card_type": "ADULT",
      "boarding_stop_id": "STP-1000",
      "alighting_stop_id": "STP-2000",
      "transfer_count": 1,
      "extra": "not-allowed",
    }

    error_payload = validate_payload_and_build_error(
      context=self.context,
      payload=payload,
      schema_domain="api",
      schema_name="fare-estimate-request.v1.json",
    )

    self.assertIsNotNone(error_payload)
    self.assertEqual("VALIDATION_ERROR", error_payload["error"]["code"])
    self.assertEqual(400, error_payload["error"]["http_status"])


if __name__ == "__main__":
  unittest.main()
