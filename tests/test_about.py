"""Credits and license metadata shown to users."""

from __future__ import annotations

import pyqt6_linguistic_tools
from pyqt6_linguistic_tools import (
    AUTHOR_EMAIL,
    AUTHOR_NAME,
    LICENSE_NAME,
    LICENSE_URL,
    PROJECT_DESCRIPTION,
    PROJECT_SUMMARY,
    PROJECT_TITLE,
    PROJECT_URL,
    about_text_html,
    about_text_plain,
)


def test_credits_name_the_author_and_a_contact_address():
    assert AUTHOR_NAME == "Washington Indacochea Delgado"
    assert AUTHOR_EMAIL == "linuxfrontier@proton.me"
    assert PROJECT_URL == "https://github.com/wachin/pyqt6-linguistic-tools"
    plain = about_text_plain("1.0.0")
    assert AUTHOR_NAME in plain
    assert AUTHOR_EMAIL in plain
    assert PROJECT_URL in plain


def test_credits_include_the_version_and_the_gpl_license():
    plain = about_text_plain("9.9.9")
    assert "9.9.9" in plain
    assert "GPL-3.0-only" in LICENSE_NAME
    assert "GNU General Public License" in plain


def test_plain_text_description_is_complete():
    assert PROJECT_SUMMARY
    assert "PyQt6" in PROJECT_SUMMARY
    assert "Hunspell" in PROJECT_DESCRIPTION


def test_html_credits_are_rich_text_and_link_the_details():
    html = about_text_html("1.0.0")
    assert html.startswith("<h3>")
    assert PROJECT_TITLE in html
    assert "<b>Author:</b>" in html
    assert f'mailto:{AUTHOR_EMAIL}' in html
    assert f'href="{PROJECT_URL}"' in html
    assert f'href="{LICENSE_URL}"' in html


def test_html_credits_escape_untrusted_values():
    assert "&lt;1.0&gt;" in about_text_html("<1.0>")


def test_metadata_is_exported_from_the_package():
    assert pyqt6_linguistic_tools.about_text_plain is about_text_plain
    for name in (
        "AUTHOR_EMAIL",
        "AUTHOR_NAME",
        "LICENSE_NAME",
        "PROJECT_DESCRIPTION",
        "PROJECT_SUMMARY",
        "PROJECT_TITLE",
        "PROJECT_URL",
    ):
        assert name in pyqt6_linguistic_tools.__all__
