from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from .error_response import AppError, build_error_response
from .trace_context import RequestContext

SCHEMA_ROOT = Path(__file__).resolve().parents[2] / "schemas"
SUPPORTED_SCHEMA_DOMAINS = {"api", "events", "internal"}


@dataclass(frozen=True)
class ValidationIssue:
  path: str
  message: str


class SchemaValidationError(AppError):
  def __init__(self, message: str, issues: list[ValidationIssue] | None = None):
    details = {
      "issues": [
        {"path": issue.path, "message": issue.message}
        for issue in (issues or [])
      ],
    }
    super().__init__(
      code="VALIDATION_ERROR",
      message=message,
      details=details,
    )
    self.issues = issues or []


def get_schema_path(schema_domain: str, schema_name: str) -> Path:
  domain = schema_domain.strip().lower()
  if domain not in SUPPORTED_SCHEMA_DOMAINS:
    raise ValueError(f"Unsupported schema domain: {schema_domain}")

  candidate = Path(schema_name)
  if candidate.is_absolute() or ".." in candidate.parts:
    raise ValueError(f"Invalid schema name: {schema_name}")

  schema_path = SCHEMA_ROOT / domain / candidate
  if not schema_path.exists():
    raise FileNotFoundError(f"Schema not found: {schema_path}")

  return schema_path


def load_schema(schema_domain: str, schema_name: str) -> dict[str, Any]:
  schema_path = get_schema_path(schema_domain=schema_domain, schema_name=schema_name)
  with schema_path.open(encoding="utf-8-sig") as file:
    return json.load(file)


def validate_payload(
  payload: Any,
  schema_domain: str,
  schema_name: str,
) -> None:
  schema = load_schema(schema_domain=schema_domain, schema_name=schema_name)
  issues: list[ValidationIssue] = []
  _validate_node(value=payload, schema=schema, path="$", issues=issues)
  if issues:
    first = issues[0]
    message = f"Schema validation failed at {first.path}: {first.message}"
    raise SchemaValidationError(message=message, issues=issues)


def validate_payload_and_build_error(
  context: RequestContext,
  payload: Any,
  schema_domain: str,
  schema_name: str,
) -> dict[str, Any] | None:
  try:
    validate_payload(
      payload=payload,
      schema_domain=schema_domain,
      schema_name=schema_name,
    )
    return None
  except SchemaValidationError as error:
    return build_error_response(
      context=context,
      code=error.code,
      message=error.message,
    )


def _validate_node(
  value: Any,
  schema: dict[str, Any],
  path: str,
  issues: list[ValidationIssue],
) -> None:
  schema_type = schema.get("type")
  if schema_type and not _is_valid_type(value=value, schema_type=schema_type):
    issues.append(
      ValidationIssue(path=path, message=f"expected type '{schema_type}'"),
    )
    return

  _validate_enum_and_const(value=value, schema=schema, path=path, issues=issues)

  if schema_type == "object":
    _validate_object(value=value, schema=schema, path=path, issues=issues)
  elif schema_type == "array":
    _validate_array(value=value, schema=schema, path=path, issues=issues)
  elif schema_type == "string":
    _validate_string(value=value, schema=schema, path=path, issues=issues)
  elif schema_type in {"integer", "number"}:
    _validate_number(value=value, schema=schema, path=path, issues=issues)


def _validate_enum_and_const(
  value: Any,
  schema: dict[str, Any],
  path: str,
  issues: list[ValidationIssue],
) -> None:
  if "enum" in schema and value not in schema["enum"]:
    issues.append(ValidationIssue(path=path, message="value is not in enum"))

  if "const" in schema and value != schema["const"]:
    issues.append(ValidationIssue(path=path, message=f"value must be '{schema['const']}'"))


def _validate_object(
  value: dict[str, Any],
  schema: dict[str, Any],
  path: str,
  issues: list[ValidationIssue],
) -> None:
  required = schema.get("required", [])
  properties = schema.get("properties", {})
  allow_additional = schema.get("additionalProperties", True)

  for required_key in required:
    if required_key not in value:
      issues.append(
        ValidationIssue(path=f"{path}.{required_key}", message="missing required field"),
      )

  for key, child_value in value.items():
    child_path = f"{path}.{key}"
    child_schema = properties.get(key)
    if child_schema is None:
      if allow_additional is False:
        issues.append(ValidationIssue(path=child_path, message="additional property is not allowed"))
      continue
    _validate_node(
      value=child_value,
      schema=child_schema,
      path=child_path,
      issues=issues,
    )


def _validate_array(
  value: list[Any],
  schema: dict[str, Any],
  path: str,
  issues: list[ValidationIssue],
) -> None:
  item_schema = schema.get("items")
  if not item_schema:
    return

  for index, item in enumerate(value):
    _validate_node(
      value=item,
      schema=item_schema,
      path=f"{path}[{index}]",
      issues=issues,
    )


def _validate_string(
  value: str,
  schema: dict[str, Any],
  path: str,
  issues: list[ValidationIssue],
) -> None:
  min_length = schema.get("minLength")
  if min_length is not None and len(value) < min_length:
    issues.append(ValidationIssue(path=path, message=f"length must be >= {min_length}"))

  value_format = schema.get("format")
  if value_format == "date-time":
    _validate_datetime(value=value, path=path, issues=issues)


def _validate_datetime(
  value: str,
  path: str,
  issues: list[ValidationIssue],
) -> None:
  normalized = value
  if value.endswith("Z"):
    normalized = f"{value[:-1]}+00:00"

  try:
    datetime.fromisoformat(normalized)
  except ValueError:
    issues.append(ValidationIssue(path=path, message="invalid date-time format"))


def _validate_number(
  value: int | float,
  schema: dict[str, Any],
  path: str,
  issues: list[ValidationIssue],
) -> None:
  minimum = schema.get("minimum")
  maximum = schema.get("maximum")

  if minimum is not None and value < minimum:
    issues.append(ValidationIssue(path=path, message=f"value must be >= {minimum}"))
  if maximum is not None and value > maximum:
    issues.append(ValidationIssue(path=path, message=f"value must be <= {maximum}"))


def _is_valid_type(value: Any, schema_type: str) -> bool:
  if schema_type == "object":
    return isinstance(value, dict)
  if schema_type == "array":
    return isinstance(value, list)
  if schema_type == "string":
    return isinstance(value, str)
  if schema_type == "boolean":
    return isinstance(value, bool)
  if schema_type == "integer":
    return isinstance(value, int) and not isinstance(value, bool)
  if schema_type == "number":
    return (isinstance(value, int) or isinstance(value, float)) and not isinstance(value, bool)
  return True
