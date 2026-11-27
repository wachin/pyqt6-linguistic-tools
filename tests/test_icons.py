"""The packaged application icon shown on the toolkit's own windows."""

from __future__ import annotations

import os
from importlib.resources import files

import pytest


os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
pytest.importorskip("PyQt6", reason="PyQt6 is an optional dependency")

from PyQt6.QtWidgets import QApplication  # noqa: E402

from pyqt6_linguistic_tools.qt.icons import (  # noqa: E402
    application_icon,
    application_pixmap,
)


@pytest.fixture(scope="module")
def application():
    return QApplication.instance() or QApplication([])


def test_icon_source_and_raster_ship_with_the_package():
    package = files("pyqt6_linguistic_tools").joinpath("icons")
    assert package.joinpath("app.svg").is_file()
    assert package.joinpath("app-256.png").is_file()


def test_application_icon_is_usable_at_window_and_taskbar_sizes(application):
    icon = application_icon()
    assert not icon.isNull()
    for size in (16, 32, 64, 256):
        assert not icon.pixmap(size, size).isNull()


def test_application_pixmap_keeps_the_requested_square_size(application):
    pixmap = application_pixmap(64)
    assert not pixmap.isNull()
    assert (pixmap.width(), pixmap.height()) == (64, 64)
