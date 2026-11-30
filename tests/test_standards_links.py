import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from urllib.parse import urlparse

from i18n import set_language
from metadata_profiles.standards_fr import STANDARDS_FR
from metadata_profiles.standards_registry import STANDARDS_REGISTRY, get_standard_info
from ui.standards_view import all_standards_html, link_items, standard_line_html


def test_every_standard_has_well_formed_https_links():
    for ctx, info in STANDARDS_REGISTRY.items():
        for label, url in link_items(info):
            parsed = urlparse(url)
            assert parsed.scheme == "https" and parsed.netloc, (ctx, url)
            assert label.strip(), (ctx, url)


def test_extra_links_are_translated_alongside():
    for ctx, fr in STANDARDS_FR.items():
        extra_en = STANDARDS_REGISTRY[ctx].get("extra_links") or []
        extra_fr = fr.get("extra_links") or []
        assert len(extra_en) == len(extra_fr), ctx
        assert [u for _, u in extra_en] == [u for _, u in extra_fr], ctx


def test_known_dead_links_are_gone():
    dead = ("bioimage-archive/rembi/", "appendices/microscopy.html", "beps/bep_020.html",
            "leica-microsystems.com/science-lab", "laser-las-file-format-exchange-activities")
    urls = " ".join(u for info in STANDARDS_REGISTRY.values() for _, u in link_items(info))
    for fragment in dead:
        assert fragment not in urls, fragment


def test_standards_html_lists_every_context_and_current_first():
    set_language("EN")
    html = all_standards_html("Cryo-EM")
    for ctx in STANDARDS_REGISTRY:
        assert ctx in html
    assert html.index("Cryo-EM") < html.index("Vector GIS")
    line = standard_line_html("Cryo-EM")
    assert "mrc2014" in line and get_standard_info("Cryo-EM")["standard_name"] in line
    assert standard_line_html("No such context") == ""
