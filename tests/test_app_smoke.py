"""Smoke test: the landing page runs and ships its motion layer."""
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = Path(__file__).resolve().parent.parent / "app.py"


def _markdown_blob(at: AppTest) -> str:
    return "\n".join(m.value for m in at.markdown)


def test_app_runs_without_exception():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    assert not at.exception


def test_motion_css_injected_once_with_reduced_motion_guards():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    blob = _markdown_blob(at)
    assert blob.count("capitup-motion") == 1
    assert "--ease-spring" in blob
    assert "@media (prefers-reduced-motion: no-preference)" in blob
    assert "@media (prefers-reduced-motion: reduce)" in blob
    # magnetic lean only for fine pointers
    assert "(pointer: fine)" in blob


def test_magnetic_cta_keeps_link_and_label():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    blob = _markdown_blob(at)
    assert 'class="dock-wa-btn" href="https://wa.me/' in blob
    assert '<span class="mag-label">WhatsApp Desk</span>' in blob
    assert '<span class="mag-zones" aria-hidden="true">' in blob
    assert blob.count("<span></span>") == 9


def test_cards_still_link_to_tally_forms():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    blob = _markdown_blob(at)
    for form in ("KYbbbD", "A7Z1GD", "PdKVJb"):
        assert f"https://tally.so/r/{form}" in blob
