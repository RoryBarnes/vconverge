"""vconverge: run VPLanet parameter sweeps until their outputs converge."""

from importlib.metadata import PackageNotFoundError, version

from .vconverge import vconverge

try:
    # setuptools_scm writes this file when the package is built or installed.
    from .vconverge_version import __version__
except ImportError:
    # A source checkout that was never built has no generated version file.
    try:
        __version__ = version("vconverge")
    except PackageNotFoundError:
        __version__ = "unknown"

__all__ = ["vconverge", "__version__"]
