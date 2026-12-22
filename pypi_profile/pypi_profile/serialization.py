"""Shared JSON and TOML helpers with optional fast backends."""

from __future__ import annotations

import importlib
import json as stdlib_json
import types
from collections.abc import Callable
from pathlib import Path
from typing import Any, cast

# importlib keeps the optional accelerator typed the same whether or not it is installed.
rtoml: types.ModuleType | None
try:
    rtoml = importlib.import_module("rtoml")
except ImportError:
    rtoml = None

import tomllib as stdlib_toml  # noqa: E402

JSON_BACKEND = "json"
TOML_BACKEND = "rtoml" if rtoml is not None else stdlib_toml.__name__

JSONDecodeError = stdlib_json.JSONDecodeError


class TOMLDecodeError(ValueError):
    """Raised when TOML parsing fails across supported backends."""


def _normalize_text(data: str | bytes | bytearray | memoryview) -> str:
    if isinstance(data, str):
        return data
    return bytes(data).decode("utf-8")


def json_loads(data: str | bytes | bytearray | memoryview) -> Any:
    """Load JSON from text or bytes."""
    return stdlib_json.loads(_normalize_text(data))


def json_dumps(
    value: Any,
    *,
    indent: int | None = None,
    sort_keys: bool = False,
    separators: tuple[str, str] | None = None,
    default: Callable[[Any], Any] | None = None,
) -> str:
    """Dump JSON to text."""
    return stdlib_json.dumps(
        value,
        indent=indent,
        sort_keys=sort_keys,
        separators=separators,
        default=default,
        ensure_ascii=False,
    )


def json_dumps_bytes(
    value: Any,
    *,
    indent: int | None = None,
    sort_keys: bool = False,
    separators: tuple[str, str] | None = None,
    default: Callable[[Any], Any] | None = None,
) -> bytes:
    """Dump JSON to UTF-8 bytes."""
    return json_dumps(
        value,
        indent=indent,
        sort_keys=sort_keys,
        separators=separators,
        default=default,
    ).encode("utf-8")


def toml_load(source: str | Path | Any) -> dict[str, Any]:
    """Load TOML from a path, file handle, or string."""
    if rtoml is not None:
        try:
            if hasattr(source, "read"):
                # rtoml.load only accepts text handles; callers pass binary ones (tomllib's contract)
                data = source.read()
                text = data.decode("utf-8") if isinstance(data, bytes) else data
                return cast(dict[str, Any], rtoml.loads(text))
            return cast(dict[str, Any], rtoml.load(source))
        except rtoml.TomlParsingError as exc:
            raise TOMLDecodeError(str(exc)) from exc

    try:
        if isinstance(source, Path):
            with open(source, "rb") as fh:
                return stdlib_toml.load(fh)
        if hasattr(source, "read"):
            return stdlib_toml.load(source)
        return stdlib_toml.loads(_normalize_text(source))
    except stdlib_toml.TOMLDecodeError as exc:
        raise TOMLDecodeError(str(exc)) from exc


def toml_load_path(path: Path) -> dict[str, Any]:
    """Load TOML from *path*."""
    return toml_load(path)
