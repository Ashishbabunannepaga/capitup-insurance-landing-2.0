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
    # exactly 9 hover zones inside the WhatsApp button (the 3D card has its own 9)
    assert blob.count('<span class="mag-zones" aria-hidden="true">' + "<span></span>" * 9 + "</span>") == 1


def test_cards_still_link_to_tally_forms():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    blob = _markdown_blob(at)
    for form in ("KYbbbD", "A7Z1GD", "PdKVJb"):
        assert f"https://tally.so/r/{form}" in blob


def test_motion_css_shares_the_base_style_block():
    # One markdown element for all CSS: an extra style-only element adds a 16px gap.
    at = AppTest.from_file(str(APP)).run(timeout=30)
    style_blocks = [m.value for m in at.markdown if m.value.lstrip().startswith("<style>")]
    assert len(style_blocks) == 1
    assert "capitup-motion" in style_blocks[0]


def test_page_entrance_is_single_and_motion_guarded():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    blob = _markdown_blob(at)
    assert blob.count("@keyframes page-enter") == 1
    assert "animation: page-enter var(--motion-page) var(--ease-out) backwards" in blob
    # entrance lives inside the no-preference block, never unconditional
    guarded = blob.split("@media (prefers-reduced-motion: no-preference) {", 1)[1]
    assert guarded.index(".block-container") < guarded.index("}")


def test_3d_health_card_markup_and_fallbacks():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    blob = _markdown_blob(at)
    # two real faces on a preserve-3d card, exposed to AT as one image
    assert '<div class="idcard-stage" role="img" aria-label="CapitUp Insurance health card">' in blob
    assert blob.count('class="idcard-face idcard-front"') == 1
    assert blob.count('class="idcard-face idcard-back"') == 1
    assert "transform-style: preserve-3d" in blob
    assert "backface-visibility: hidden" in blob
    # brand line + health copy reused from existing content, not invented
    assert "CAPITUP INSURANCE" in blob
    assert "Health &amp; Medical" in blob and "10,000+ Cashless • Tax Saver 80D" in blob
    # pointer tilt zones are hidden from AT, 9 of them
    assert '<span class="tilt-zones" aria-hidden="true">' + "<span></span>" * 9 + "</span>" in blob
    # static under reduced motion, flat front without 3D support
    reduce_block = blob.split("@media (prefers-reduced-motion: reduce)", 1)[1]
    assert ".idcard, .idcard-shadow { animation: none; }" in reduce_block
    assert "@supports not (transform-style: preserve-3d)" in blob
    # no <script>: Streamlit strips it, and the page must work without JS motion
    assert "<script" not in blob



def test_card_mark_is_a_small_downscaled_logo():
    import re

    at = AppTest.from_file(str(APP)).run(timeout=30)
    blob = _markdown_blob(at)
    m = re.search(r'class="idcard-mark" src="data:image/webp;base64,([A-Za-z0-9+/=]+)" alt=""', blob)
    assert m, "card mark should be an inline, decorative WebP"
    # full logo.png would be ~160 KB of base64; the 64px mark must stay tiny
    assert len(m.group(1)) < 8_000
