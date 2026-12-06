"""Pure BP-DEMO-FIX-20261206-12/2 fix for the native Tulupy story link.

Run enhance_bp_arrows(t) after the other BP HTML transformations, before writing
the final HTML/hash. Importing and calling this module perform no I/O.
"""

import re
from html.parser import HTMLParser


class _Story(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.lines = [0] + [m.end() for m in re.finditer("\n", source)]
        self.begin = None
        self.depth = 0
        self.span = None
        self.feed(source)

    def _position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        if self.span is not None or tag != "div":
            return
        if self.begin is None:
            if dict(attrs).get("id") != "rec1563205811":
                return
            self.begin = self._position()
        self.depth += 1

    def handle_endtag(self, tag):
        if self.begin is None or self.span is not None or tag != "div":
            return
        self.depth -= 1
        if self.depth == 0:
            self.span = (self.begin, self.source.index(">", self._position()) + 1)

    def handle_startendtag(self, tag, attrs):
        pass


_LINK = re.compile(
    r"<a\b(?=[^>]*\bdata-lid=([\"'])1763138851882\1)"
    r"(?=[^>]*\bhref=([\"'])#tulupy\2)[^>]*>.*?</a>", re.I | re.S,
)
_ICON = re.compile(
    r"<span\b[^>]*\bclass=[\"']t-btntext__icon[\"'][^>]*>.*?</span>", re.I | re.S,
)
_TEXT = re.compile(
    r"(<span\b[^>]*\bclass=[\"']t-btntext__text[\"'][^>]*>)"
    r"Смотреть видео(?:\s*(?:→|&rarr;|&#8594;|&#x2192;))?(</span>)",
)


def enhance_bp_arrows(html):
    """Use the neighbouring native SVG arrow for this one native video link."""
    if "rec1563205811" not in html or "1763138851882" not in html:
        return html
    span = _Story(html).span
    if span is None:
        return html
    start, end = span
    story = html[start:end]
    native_icon = _ICON.search(story)
    if native_icon is None:
        return html
    icon = native_icon[0]

    def update(match):
        anchor = match[0]
        text = _TEXT.search(anchor)
        if text is None:
            return anchor
        # Native has_icon suppresses the fallback text ::after arrow. Copy the
        # exact neighbour icon so its asset, size, colour, and gap stay native.
        opening_end = anchor.index(">") + 1
        opening = re.sub(
            r"\bclass=([\"'])(.*?)\1",
            lambda m: "class=" + m[1] + m[2] + (
                "" if "t-btntext_has_icon" in m[2].split() else " t-btntext_has_icon"
            ) + m[1],
            anchor[:opening_end], count=1, flags=re.S,
        )
        anchor = opening + anchor[opening_end:]
        has_icon = _ICON.search(anchor) is not None
        anchor = _TEXT.sub(
            lambda m: m[1] + "Смотреть видео" + m[2] + ("" if has_icon else icon),
            anchor, count=1,
        )
        return _ICON.sub(lambda m: icon, anchor, count=1) if has_icon else anchor

    story = _LINK.sub(update, story, count=1)
    return html[:start] + story + html[end:]
