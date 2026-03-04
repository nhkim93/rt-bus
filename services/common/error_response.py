from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .trace_context import RequestContext


@dataclass(frozen=True)
class ErrorSpec:
  http_status: int
  retryable: bool


ERROR_SPECS: dict[str, ErrorSpec] = {
  "VALIDATION_ERROR": ErrorSpec(http_status=400, retryable=False),
  "UNAUTHORIZED": ErrorSpec(http_status=401, retryable=False),
  "FORBIDDEN": ErrorSpec(http_status=403, retryable=False),
  "NOT_FOUND": ErrorSpec(http_status=404, retryable=False),
  "EXT_TIMEOUT": ErrorSpec(http_status=504, retryable=True),
  "EXT_UNAVAILABLE": ErrorSpec(http_status=503, retryable=True),
  "INTERNAL_ERROR": ErrorSpec(http_status=500, retryable=True),
}


class AppError(Exception):
  def __init__(self, code: str, message: str, details: dict[str, Any] | None = None):
    super().__init__(message)
    if code not in ERROR_SPECS:
      raise ValueError(f"Unsupported error code: {code}")
    self.code = code
    self.message = message
    self.details = details or {}

  @property
  def spec(self) -> ErrorSpec:
    return ERROR_SPECS[self.code]


def get_error_spec(code: str) -> ErrorSpec:
  spec = ERROR_SPECS.get(code)
  if spec is None:
    raise ValueError(f"Unsupported error code: {code}")
  return spec


def build_error_response(
  context: RequestContext,
  code: str,
  message: str,
) -> dict[str, Any]:
  spec = get_error_spec(code)
  return {
    "trace_id": context.trace_id,
    "error": {
      "http_status": spec.http_status,
      "code": code,
      "message": message,
      "retryable": spec.retryable,
    },
  }


def build_error_response_from_exception(
  context: RequestContext,
  error: AppError,
) -> dict[str, Any]:
  return build_error_response(
    context=context,
    code=error.code,
    message=error.message,
  )
