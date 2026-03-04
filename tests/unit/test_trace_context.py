import unittest
from uuid import UUID

from services.common.trace_context import (
  REQUEST_ID_HEADER,
  TRACE_ID_HEADER,
  attach_context_to_response,
  build_log_fields,
  extract_or_create_context,
  propagate_context_headers,
)


def assert_is_uuid(value: str) -> None:
  UUID(value)


class TraceContextTests(unittest.TestCase):
  def test_generate_ids_when_headers_absent(self) -> None:
    context = extract_or_create_context(headers={})

    assert_is_uuid(context.trace_id)
    assert_is_uuid(context.request_id)
    self.assertNotEqual(context.trace_id, context.request_id)

  def test_keep_existing_ids_and_attach_to_response_and_log(self) -> None:
    headers = {
      TRACE_ID_HEADER: "trace-fixed-001",
      REQUEST_ID_HEADER: "request-fixed-001",
      "X-Channel-Id": "MOBILE",
    }
    context = extract_or_create_context(headers=headers)

    response = attach_context_to_response({"status": "ok"}, context)
    log_fields = build_log_fields(context, component="mci")

    self.assertEqual("trace-fixed-001", context.trace_id)
    self.assertEqual("request-fixed-001", context.request_id)
    self.assertEqual("trace-fixed-001", response["trace_id"])
    self.assertEqual("request-fixed-001", response["request_id"])
    self.assertEqual("trace-fixed-001", log_fields["trace_id"])
    self.assertEqual("request-fixed-001", log_fields["request_id"])

  def test_header_lookup_is_case_insensitive(self) -> None:
    headers = {
      "x-trace-id": "trace-lower",
      "x-request-id": "request-lower",
    }

    context = extract_or_create_context(headers=headers)

    self.assertEqual("trace-lower", context.trace_id)
    self.assertEqual("request-lower", context.request_id)

  def test_propagate_context_headers_merges_with_existing_headers(self) -> None:
    context = extract_or_create_context(headers={})
    outgoing = propagate_context_headers(
      context=context,
      headers={"Content-Type": "application/json"},
    )

    self.assertEqual("application/json", outgoing["Content-Type"])
    self.assertEqual(context.trace_id, outgoing[TRACE_ID_HEADER])
    self.assertEqual(context.request_id, outgoing[REQUEST_ID_HEADER])


if __name__ == "__main__":
  unittest.main()
