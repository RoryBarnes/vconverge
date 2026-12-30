"""Unit tests for the package's __version__ attribute."""

import importlib
import sys
from unittest import mock

import vconverge


def test_version_is_a_nonempty_string():
    """vconverge.__version__ exists and is a non-empty string."""
    assert isinstance(vconverge.__version__, str)
    assert vconverge.__version__


def test_version_matches_installed_metadata():
    """The exported version is the one the installed distribution records."""
    from importlib.metadata import version

    assert vconverge.__version__ == version("vconverge")


def test_version_falls_back_without_generated_file(monkeypatch):
    """Without vconverge_version.py, __version__ comes from the package metadata."""
    monkeypatch.setitem(sys.modules, "vconverge.vconverge_version", None)
    with mock.patch("importlib.metadata.version", return_value="9.9.9"):
        moduleReloaded = importlib.reload(vconverge)
    try:
        assert moduleReloaded.__version__ == "9.9.9"
    finally:
        monkeypatch.undo()
        importlib.reload(vconverge)
