"""Project metadata shared by the About dialog, packaging and documentation.

Keeping the credits here means the dialog, the README and the package metadata
cannot drift apart.  Nothing in this module imports Qt, so the core stays usable
without PyQt6 installed.
"""

from __future__ import annotations

from html import escape

PROJECT_NAME = "pyqt6-linguistic-tools"
PROJECT_TITLE = "PyQt6 Linguistic Tools"
PROJECT_SUMMARY = (
    "Portable spell checking, suggestions, personal words, thesaurus and a "
    "verified dictionary manager for Python and PyQt6 applications, without "
    "native dependencies."
)
PROJECT_DESCRIPTION = (
    "PyQt6 Linguistic Tools gives Python and PyQt6 applications portable spell "
    "checking, spelling suggestions, personal and ignored words, a thesaurus, "
    "and a verified dictionary download manager. The Spylls and PyThes engines "
    "are pure Python, so the same code runs on Linux, Windows and macOS without "
    "bundling Hunspell, MyThes or KDE Frameworks: Linux system dictionaries are "
    "discovered automatically, while Windows and macOS download validated "
    "bundles from the LibreOffice corpus. The optional Qt layer adds editor "
    "highlighting, a suggestions context menu, a thesaurus browser and the "
    "Dictionary Download Manager."
)
AUTHOR_NAME = "Washington Indacochea Delgado"
AUTHOR_EMAIL = "linuxfrontier@proton.me"
PROJECT_URL = "https://github.com/wachin/pyqt6-linguistic-tools"
LICENSE_NAME = "GNU General Public License v3.0 only (GPL-3.0-only)"
LICENSE_URL = "https://www.gnu.org/licenses/gpl-3.0.html"


def about_lines(version: str | None = None) -> list[str]:
    """Return the plain-text credits, one line per detail."""

    lines = [PROJECT_TITLE]
    if version:
        lines.append(f"Version: {version}")
    lines.extend(
        (
            PROJECT_SUMMARY,
            "",
            f"Author: {AUTHOR_NAME}",
            f"Email: {AUTHOR_EMAIL}",
            f"Website: {PROJECT_URL}",
            f"License: {LICENSE_NAME}",
            LICENSE_URL,
        )
    )
    return lines


def about_text_plain(version: str | None = None) -> str:
    """Return the credits as plain text, for logs and terminals."""

    return "\n".join(about_lines(version))


def about_text_html(version: str | None = None) -> str:
    """Return the credits as rich text for ``QMessageBox.about``."""

    version_line = (
        f"<p><b>Version:</b> {escape(version)}</p>" if version else ""
    )
    return (
        f"<h3>{escape(PROJECT_TITLE)}</h3>"
        f"<p>{escape(PROJECT_SUMMARY)}</p>"
        f"{version_line}"
        "<p>"
        f"<b>Author:</b> {escape(AUTHOR_NAME)}<br>"
        f"<b>Email:</b> <a href=\"mailto:{escape(AUTHOR_EMAIL)}\">"
        f"{escape(AUTHOR_EMAIL)}</a><br>"
        f"<b>Website:</b> <a href=\"{escape(PROJECT_URL)}\">"
        f"{escape(PROJECT_URL)}</a><br>"
        f"<b>License:</b> <a href=\"{escape(LICENSE_URL)}\">"
        f"{escape(LICENSE_NAME)}</a>"
        "</p>"
        f"<p>{escape(PROJECT_DESCRIPTION)}</p>"
    )


__all__ = [
    "AUTHOR_EMAIL",
    "AUTHOR_NAME",
    "LICENSE_NAME",
    "LICENSE_URL",
    "PROJECT_DESCRIPTION",
    "PROJECT_NAME",
    "PROJECT_SUMMARY",
    "PROJECT_TITLE",
    "PROJECT_URL",
    "about_lines",
    "about_text_html",
    "about_text_plain",
]
