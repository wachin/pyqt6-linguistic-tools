"""Render the application icon from SVG into the runtime PNG and a Windows ICO.

Usage::

    python3 tools/render-app-icon.py

Writes:

* ``src/pyqt6_linguistic_tools/icons/app-256.png`` — the raster icon ``QIcon``
  loads, so a missing Qt SVG image plugin cannot leave the window without one
* ``docs/assets/app.ico`` — a multi-size Windows icon (16, 24, 32, 48, 64, 128
  and 256 px) for installers, shortcuts and the executable resource

Requires PyQt6 with QtSvg; the toolkit already needs PyQt6 for its Qt layer.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PyQt6.QtCore import QRectF
from PyQt6.QtGui import QColor, QGuiApplication, QImage, QPainter
from PyQt6.QtSvg import QSvgRenderer

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "src" / "pyqt6_linguistic_tools" / "icons" / "app.svg"
PNG_OUTPUT = ROOT / "src" / "pyqt6_linguistic_tools" / "icons" / "app-256.png"
ICO_OUTPUT = ROOT / "docs" / "assets" / "app.ico"
PNG_SIZE = 256
ICO_SOURCE_SIZE = 1024
ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)


def render_svg(path: Path, size: int) -> QImage:
    """Render *path* into a transparent square image of *size* pixels."""

    renderer = QSvgRenderer(str(path))
    if not renderer.isValid():
        raise SystemExit(f"not a valid SVG: {path}")
    image = QImage(size, size, QImage.Format.Format_ARGB32)
    image.fill(QColor(0, 0, 0, 0))
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
    renderer.render(painter, QRectF(0, 0, size, size))
    painter.end()
    return image


def save_png(image: QImage, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not image.save(str(destination), "PNG"):
        raise SystemExit(f"could not write {destination}")
    print(f"written: {destination} ({image.width()}x{image.height()})")


def save_ico(image: QImage, destination: Path) -> None:
    from PIL import Image

    destination.parent.mkdir(parents=True, exist_ok=True)
    image = image.convertToFormat(QImage.Format.Format_RGBA8888)
    buffer = image.bits()
    buffer.setsize(image.sizeInBytes())
    raster = Image.frombytes("RGBA", (image.width(), image.height()), bytes(buffer))
    raster.save(destination, format="ICO", sizes=[(size, size) for size in ICO_SIZES])
    print(f"written: {destination} (sizes: {', '.join(str(size) for size in ICO_SIZES)})")


def main() -> int:
    if not SOURCE.is_file():
        raise SystemExit(f"missing icon source: {SOURCE}")

    application = QGuiApplication(sys.argv[:1])
    save_png(render_svg(SOURCE, PNG_SIZE), PNG_OUTPUT)
    save_ico(render_svg(SOURCE, ICO_SOURCE_SIZE), ICO_OUTPUT)
    del application
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
