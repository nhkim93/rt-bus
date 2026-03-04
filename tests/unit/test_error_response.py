import json
import unittest
from pathlib import Path

from services.common.error_response import (
  AppError,
  build_error_response,
  build_error_response_from_exception,
  get_error_spec,
)
from services.common.trace_context import RequestContext


class ErrorResponseTests(unittest.TestCase):
  def setUp(self) -> None:
    self.context = RequestContext(
      trace_id="trace-fixed-002",
      request_id="request-fixed-002",
    )

  def test_get_error_spec_returns_consistent_status_and_retryable(self) -> None:
    spec = get_error_spec("VALIDATION_ERROR")
    self.assertEqual(400, spec.http_status)
    self.assertFalse(spec.retryable)

    ext_spec = get_error_spec("EXT_TIMEOUT")
    self.assertEqual(504, ext_spec.http_status)
    self.assertTrue(ext_spec.retryable)

  def test_build_error_response_matches_error_code_mapping(self) -> None:
    payload = build_error_response(
      context=self.context,
      code="NOT_FOUND",
      message="Route not found",
    )
    self.assertEqual("trace-fixed-002", payload["trace_id"])
    self.assertEqual(404, payload["error"]["http_status"])
    self.assertEqual("NOT_FOUND", payload["error"]["code"])
    self.assertFalse(payload["error"]["retryable"])

  def test_build_error_response_from_exception(self) -> None:
    error = AppError(code="EXT_UNAVAILABLE", message="Provider unavailable")
    payload = build_error_response_from_exception(context=self.context, error=error)

    self.assertEqual(503, payload["error"]["http_status"])
    self.assertEqual("EXT_UNAVAILABLE", payload["error"]["code"])
    self.assertTrue(payload["error"]["retryable"])

  def test_unsupported_error_code_raises_value_error(self) -> None:
    with self.assertRaises(ValueError):
      get_error_spec("UNKNOWN")

    with self.assertRaises(ValueError):
      AppError(code="UNKNOWN", message="Invalid")

  def test_payload_passes_error_schema_contract(self) -> None:
    payload = build_error_response(
      context=self.context,
      code="INTERNAL_ERROR",
      message="Unexpected internal error",
    )
    schema = _load_error_schema()
    _assert_payload_matches_error_schema(self, payload, schema)


def _load_error_schema() -> dict:
  root = Path(__file__).resolve().parents[2]
  schema_path = root / "schemas" / "api" / "error-response.v1.json"
  with schema_path.open(encoding="utf-8-sig") as file:
    return json.load(file)


def _assert_payload_matches_error_schema(
  test_case: unittest.TestCase,
  payload: dict,
  schema: dict,
) -> None:
  required = schema["required"]
  for key in required:
    test_case.assertIn(key, payload)

  test_case.assertIsInstance(payload["trace_id"], str)
  test_case.assertGreaterEqual(len(payload["trace_id"]), 1)

  error = payload["error"]
  error_schema = schema["properties"]["error"]
  for key in error_schema["required"]:
    test_case.assertIn(key, error)

  http_status = error["http_status"]
  test_case.assertGreaterEqual(http_status, error_schema["properties"]["http_status"]["minimum"])
  test_case.assertLessEqual(http_status, error_schema["properties"]["http_status"]["maximum"])

  allowed_codes = error_schema["properties"]["code"]["enum"]
  test_case.assertIn(error["code"], allowed_codes)

  test_case.assertIsInstance(error["message"], str)
  test_case.assertGreaterEqual(len(error["message"]), 1)
  test_case.assertIsInstance(error["retryable"], bool)

  # additionalProperties: false validation
  allowed_top_level = set(schema["properties"].keys())
  test_case.assertEqual(allowed_top_level, set(payload.keys()))

  allowed_error_fields = set(error_schema["properties"].keys())
  test_case.assertEqual(allowed_error_fields, set(error.keys()))


if __name__ == "__main__":
  unittest.main()
