"""The GitHub Pages demo (scripts/render_demo.py).

It is generated, not written, so what needs pinning is that it stays honest about
what it is: real output from the real catalog, with a demand profile that was pinned
rather than judged live.
"""

from __future__ import annotations

import render_demo
import render_example


def test_the_demo_says_it_is_a_demo_and_what_is_pinned():
    page = render_demo.render_demo()
    assert "Live demo." in page
    assert "demand profile" in page
    assert render_example.JUDGE_MODEL in page
    assert "<title>SpecJudge — Live demo</title>" in page


def test_the_banner_is_inside_the_page_not_before_it():
    page = render_demo.render_demo()
    assert page.index('<div class="wrap">') < page.index("Live demo.")


def test_the_demo_shows_the_same_podium_as_the_readme_example():
    comparison = render_example.build_full_comparison()
    page = render_demo.render_demo()
    names = {e.model_id: e.model_name for e in comparison.evaluations}
    for model_id in comparison.podium:
        assert names[model_id] in page


def test_the_demo_names_the_blended_ratio():
    assert "Blended @ 5:1" in render_demo.render_demo()


def test_main_writes_index_html(tmp_path):
    assert render_demo.main(["--out", str(tmp_path)]) == 0
    assert (tmp_path / "index.html").read_text(encoding="utf-8").startswith("<!doctype html>")
