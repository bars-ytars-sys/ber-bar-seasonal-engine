"""E: put the native BR house hero groups into normal flow below 640px.

Call enhance_house_mobile(t, source_url) after the other house transformations
and before the final release2-text pass, writing HTML, and hashing the manifest.
Only a marker class and scoped critical CSS are added; no original nodes move.
"""

import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


_CSS = Path(__file__).resolve().parents[2] / (
    "prevyu/lid/december-offers-20261203/br-house-mobile-flow.css"
)
_MARKER = "br-house-mobile-flow"
_GROUPS = {"1766521643226000009", "1766603799423000001", "1766521613261000007"}
_ELEMENTS = {
    "1739131635979", "1677086004441", "1766520826220000006",
    "1766521741477000001", "1766519870823000002",
}


class _HouseHero(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.lines = [0] + [m.end() for m in re.finditer("\n", source)]
        self.depth = 0
        self.active = None
        self.heroes = []
        self.feed(source)

    def _position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "div":
            if attrs.get("data-record-type") == "396":
                self.active = {
                    "depth": self.depth, "start": self._position(),
                    "opening": self.get_starttag_text(),
                    "groups": set(), "elements": set(), "h1": False,
                }
            self.depth += 1
        if self.active is not None:
            self.active["h1"] |= tag == "h1"
            if "data-group-id" in attrs:
                self.active["groups"].add(attrs["data-group-id"])
            if "data-elem-id" in attrs:
                self.active["elements"].add(attrs["data-elem-id"])

    def handle_endtag(self, tag):
        if tag != "div":
            return
        self.depth -= 1
        if self.active is not None and self.active["depth"] == self.depth:
            if self.active["h1"]:
                self.heroes.append(self.active)
            self.active = None

    def handle_startendtag(self, tag, attrs):
        pass


def enhance_house_mobile(html, source_url):
    """Enhance only a BR /doma/<house> page; leave all source content intact."""
    url = urlsplit(source_url)
    if url.hostname != "ecobr.ru" or not re.fullmatch(r"/doma/[^/]+/?", url.path):
        return html
    if f'<style id="{_MARKER}">' in html:
        return html
    heroes = _HouseHero(html).heroes
    if len(heroes) != 1:
        raise ValueError(f"Expected one native house hero: {source_url}")
    hero = heroes[0]
    if hero["groups"] != _GROUPS or not _ELEMENTS <= hero["elements"]:
        raise ValueError(f"Unexpected native house hero structure: {source_url}")
    opening = hero["opening"]
    enhanced = re.sub(
        r"\bclass=([\"'])(.*?)\1",
        lambda m: "class=" + m[1] + m[2] + " " + _MARKER + m[1],
        opening, count=1, flags=re.S,
    )
    start = hero["start"]
    html = html[:start] + enhanced + html[start + len(opening):]
    style = f'<style id="{_MARKER}">\n' + _CSS.read_text() + "</style>"
    html, count = re.subn(r"<head\b[^>]*>", lambda m: m[0] + style, html, count=1, flags=re.I)
    if count != 1:
        raise ValueError(f"Expected one head: {source_url}")
    return html
