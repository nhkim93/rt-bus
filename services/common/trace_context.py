from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, MutableMapping
from uuid import uuid4

TRACE_ID_HEADER = "X-Trace-Id"
REQUEST_ID_HEADER = "X-Request-Id"


@dataclass(frozen=True)
class RequestContext:
  trace_id: str
  request_id: str


def _clean_header_value(value: Any) -> str | None:
  if value is None:
    return None

  text = str(value).strip()
  return text if text else None


def _find_header_case_insensitive(
  headers: Mapping[str, Any],
  name: str,
) -> str | None:
  target = name.lower()
  for key, value in headers.items():
    if str(key).lower() == target:
      return _clean_header_value(value)
  return None


def _new_id() -> str:
  return str(uuid4())


def extract_or_create_context(headers: Mapping[str, Any] | None = None) -> RequestContext:
  source = headers or {}
  trace_id = _find_header_case_insensitive(source, TRACE_ID_HEADER) or _new_id()
  request_id = _find_header_case_insensitive(source, REQUEST_ID_HEADER) or _new_id()
  return RequestContext(trace_id=trace_id, request_id=request_id)


def propagate_context_headers(
  context: RequestContext,
  headers: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
  next_headers = dict(headers or {})
  next_headers[TRACE_ID_HEADER] = context.trace_id
  next_headers[REQUEST_ID_HEADER] = context.request_id
  return next_headers


def attach_context_to_response(
  payload: MutableMapping[str, Any] | None,
  context: RequestContext,
) -> dict[str, Any]:
  response = dict(payload or {})
  response["trace_id"] = context.trace_id
  response["request_id"] = context.request_id
  return response


def build_log_fields(context: RequestContext, component: str) -> dict[str, str]:
  return {
    "component": component,
    "trace_id": context.trace_id,
    "request_id": context.request_id,
  }
