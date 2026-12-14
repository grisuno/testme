from __future__ import annotations

import inspect
import os
from dataclasses import dataclass
from typing import Any, Callable, TypeVar

from testme import api
from testme import determinism as det

F = TypeVar("F", bound=Callable[..., Any])

VERIFY_ENV = "TESTME_VERIFY"
FAST_ENV = "TESTME_DEV_FAST"


@dataclass(frozen=True)
class Law:
    name: str
    requires: str
    ensures: str
    proof: str | None = None
    params: tuple[str, ...] = ()

    def to_api(self) -> api.Law:
        return api.Law(
            name=self.name,
            requires=self.requires,
            ensures=self.ensures,
            proof=self.proof,
            params=self.params,
        )


def law(*, requires: str, ensures: str, proof: str | None = None) -> Callable[[F], F]:
    def decorate(fn: F) -> F:
        params = tuple(inspect.signature(fn).parameters)
        spec = Law(
            name=fn.__name__,
            requires=requires,
            ensures=ensures,
            proof=proof,
            params=params,
        )

        def wrapper(*args: Any, **kwargs: Any) -> None:
            if os.environ.get(VERIFY_ENV) == "1":
                if os.environ.get(FAST_ENV) == "1":
                    import pytest

                    pytest.skip("kernel disabled by TESTME_DEV_FAST; run without it to verify")
                result = api.verify(
                    spec.to_api(),
                    proof=spec.proof,
                    source=fn.__code__.co_filename,
                )
                if result.status == "toolchain_missing":
                    import pytest

                    pytest.skip("; ".join(diagnostic.message for diagnostic in result.diagnostics))
                if not result.ok:
                    raise AssertionError(det.canonical_json(result.to_json()))
                return
            import pytest

            pytest.skip("law fuzzing is not available in this build; run with --testme")

        wrapper.__name__ = fn.__name__
        wrapper.__qualname__ = fn.__qualname__
        wrapper.__module__ = fn.__module__
        wrapper.__doc__ = fn.__doc__
        wrapper.__testme_law__ = spec  # type: ignore[attr-defined]

        try:
            import pytest

            return pytest.mark.laws(wrapper)  # type: ignore[return-value]
        except ImportError:
            return wrapper  # type: ignore[return-value]

    return decorate
