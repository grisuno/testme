from __future__ import annotations

import hashlib
import json
import platform
import unicodedata
from pathlib import Path
from typing import Any

RECEIPT_SCHEMA = "testme.receipt/v1"


def nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def _normalize(value: Any) -> Any:
    if isinstance(value, str):
        return nfc(value)
    if isinstance(value, dict):
        return {nfc(str(key)): _normalize(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_normalize(item) for item in value]
    return value


def canonical_json(value: Any) -> str:
    return json.dumps(
        _normalize(value),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    )


def canonical_bytes(value: Any) -> bytes:
    return canonical_json(value).encode("utf-8")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def hash_map(items: dict[str, str]) -> str:
    return sha256_text(canonical_json(items))


def cache_key(
    *,
    sources: dict[str, str],
    law: dict[str, Any],
    proof: str | None,
    lean_version: str,
    python_version: str,
) -> str:
    return sha256_text(
        canonical_json(
            {
                "schema": "testme.cache/v1",
                "sources": sources,
                "law": law,
                "proof": sha256_text(proof) if proof is not None else None,
                "lean": lean_version,
                "python": python_version,
            }
        )
    )


def relative_path(path: str | Path, root: str | Path | None = None) -> str:
    resolved = Path(path).resolve()
    base = Path(root).resolve() if root is not None else Path.cwd().resolve()
    try:
        return resolved.relative_to(base).as_posix()
    except ValueError:
        return resolved.name


def platform_fingerprint() -> str:
    return sha256_text(
        canonical_json(
            {
                "python": platform.python_version(),
                "implementation": platform.python_implementation(),
            }
        )
    )
