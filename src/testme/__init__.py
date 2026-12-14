from importlib.metadata import PackageNotFoundError, version

from testme import api
from testme.law import law

try:
    __version__ = version("testme")
except PackageNotFoundError:
    __version__ = "0.0.0"

__all__ = ["api", "law", "__version__"]
