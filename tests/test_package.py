import re
from pathlib import Path

import pyqt6_linguistic_tools


def _declared_version() -> str:
    """Read the version from pyproject.toml without a TOML parser (Python 3.10)."""

    pyproject = Path(__file__).resolve().parent.parent / "pyproject.toml"
    match = re.search(
        r'^version = "([^"]+)"$',
        pyproject.read_text(encoding="utf-8"),
        re.MULTILINE,
    )
    assert match is not None, "pyproject.toml has no project version"
    return match.group(1)


def test_package_exposes_a_version():
    assert pyqt6_linguistic_tools.__version__
    assert pyqt6_linguistic_tools.__version__ == _declared_version()
