"""Application icon for the toolkit's own windows.

The icon ships as PNG so ``QIcon`` never depends on Qt's SVG image plugin, and
as the SVG source for documentation and packaging.  Bytes are read from the
package, not from a path, so the icon also works from a zipped install where a
temporary file would be deleted before ``QIcon`` paints it.
"""

from __future__ import annotations

from importlib.resources import files

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon, QPixmap

RASTER_ICON_NAME = "app-256.png"
VECTOR_ICON_NAME = "app.svg"
PACKAGE_NAME = "pyqt6_linguistic_tools"
ICON_DIRECTORY = "icons"

# Sizes QIcon keeps ready, so small window and taskbar icons are downscaled once
# with a smooth transform instead of on every paint.
_ICON_SIZES = (16, 24, 32, 48, 64, 128, 256)


def _read_icon_bytes(name: str) -> bytes | None:
    try:
        resource = files(PACKAGE_NAME).joinpath(ICON_DIRECTORY).joinpath(name)
        return resource.read_bytes()
    except (FileNotFoundError, OSError):
        return None


def application_pixmap(size: int = 64) -> QPixmap:
    """Return the icon as a square pixmap, or a null pixmap when it is missing."""

    data = _read_icon_bytes(RASTER_ICON_NAME)
    if not data:
        return QPixmap()
    pixmap = QPixmap()
    if not pixmap.loadFromData(data):
        return QPixmap()
    return pixmap.scaled(
        size,
        size,
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation,
    )


def application_icon() -> QIcon:
    """Return the toolkit window icon.

    Falls back to a themed icon when the packaged raster is missing, so a broken
    install still gets some icon instead of an empty one.
    """

    data = _read_icon_bytes(RASTER_ICON_NAME)
    if data:
        source = QPixmap()
        if source.loadFromData(data):
            icon = QIcon()
            for size in _ICON_SIZES:
                icon.addPixmap(
                    source.scaled(
                        size,
                        size,
                        Qt.AspectRatioMode.KeepAspectRatio,
                        Qt.TransformationMode.SmoothTransformation,
                    )
                )
            return icon
    return QIcon.fromTheme("accessories-dictionary")


__all__ = ["application_icon", "application_pixmap"]
