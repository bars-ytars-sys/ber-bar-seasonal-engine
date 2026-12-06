"""Pure, idempotent demo text fixes B/N; importing this file performs no I/O.

Integration: call apply_text(t) LAST, after every other HTML transformation in
both builders, immediately before saving the final HTML and calculating its
manifest hash. This module deliberately does not rebuild or write any page.
"""

import re
from html import unescape
from html.parser import HTMLParser


_NEW_YEAR = "rec3924743801"
# The shared BR consultant quiz has these record IDs in the current mirrors.
_QUIZZES = {"rec1764482151", "rec1915320621", "rec2807455501"}


class _Records(HTMLParser):
    """Find exact source spans without reserializing the surrounding HTML."""

    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.lines = [0] + [m.end() for m in re.finditer("\n", source)]
        self.depth = 0
        self.active = []
        self.spans = []
        self.feed(source)

    def _position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        if tag != "div":
            return
        record = dict(attrs).get("id")
        if record == _NEW_YEAR or record in _QUIZZES:
            self.active.append((self.depth, self._position(), record))
        self.depth += 1

    def handle_endtag(self, tag):
        if tag != "div":
            return
        self.depth -= 1
        if self.active and self.active[-1][0] == self.depth:
            _, start, record = self.active.pop()
            end = self.source.index(">", self._position()) + 1
            self.spans.append((start, end, record))

    def handle_startendtag(self, tag, attrs):
        pass


class _TextMap(HTMLParser):
    """Visible text plus original offsets, including nonbreaking entities."""

    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.lines = [0] + [m.end() for m in re.finditer("\n", source)]
        self.text = ""
        self.offsets = []
        self.feed(source)

    def _position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_data(self, data):
        start = self._position()
        self.text += data
        self.offsets.extend(range(start, start + len(data)))

    def handle_entityref(self, name):
        self._entity("&" + name + ";")

    def handle_charref(self, name):
        self._entity("&#" + name + ";")

    def _entity(self, entity):
        decoded = unescape(entity)
        self.text += decoded
        self.offsets.extend([self._position()] * len(decoded))


_CHAN_PRICE = re.compile(
    r"\s*Банный\s+чан\s*(?:[—–-]\s*)?"
    r"(?P<first_from>от\s+)?(?P<first>5)\s+500\s*₽,\s*"
    r"в\s+SPA\s+House\s+(?P<second_from>от\s+)?"
    r"(?P<second>7)\s+000\s*₽\s*"
)


def _chan_price(record):
    def update(match):
        row = match.group()
        mapped = _TextMap(row)
        price = _CHAN_PRICE.fullmatch(mapped.text)
        if price is None:
            return row
        insertions = [
            mapped.offsets[price.start(number)]
            for number, prefix in (("first", "first_from"), ("second", "second_from"))
            if price.group(prefix) is None
        ]
        for offset in sorted(insertions, reverse=True):
            row = row[:offset] + "от " + row[offset:]
        return row

    return re.sub(r"<li\b[^>]*>.*?</li\s*>", update, record, flags=re.I | re.S)


# Only empty anchors in the precise consultant sentence, immediately followed
# by its correct BR booking link. Keep their whitespace so "дом здесь" stays
# readable. The escaped copy is used by Tilda to recreate the same message.
_EMPTY_LINK = re.compile(
    r"(?P<before>забронировать\s+дом)"
    r"<a\s+href=(?P<quote>[\"'])https://tilda\.ru/booking(?P=quote)\s*>"
    r"(?P<space>(?:\s|&nbsp;|&#160;|&#x[aA]0;)*)</a\s*>"
    r"(?=<strong><a\s+href=[\"']https://ecobr\.ru/booking[\"']>)"
)
_ESCAPED_EMPTY_LINK = re.compile(
    r"(?P<before>забронировать\s+дом)"
    r"&lt;a\s+href=&quot;https://tilda\.ru/booking&quot;&gt;"
    r"(?P<space>(?:\s|&amp;nbsp;|&nbsp;|&#160;|&#x[aA]0;)*)&lt;/a&gt;"
    r"(?=&lt;strong&gt;&lt;a\s+href=&quot;https://ecobr\.ru/booking&quot;&gt;)"
)


def apply_text(html):
    """Return HTML with only B's two qualifiers and N's empty anchors fixed."""
    if not any(record in html for record in {_NEW_YEAR} | _QUIZZES):
        return html
    for start, end, record_id in sorted(_Records(html).spans, reverse=True):
        record = html[start:end]
        if record_id == _NEW_YEAR:
            record = _chan_price(record)
        else:
            for pattern in (_EMPTY_LINK, _ESCAPED_EMPTY_LINK):
                record = pattern.sub(lambda m: m["before"] + m["space"], record)
        html = html[:start] + record + html[end:]
    return html
