"""Valeria's menu/caption corrections, scoped to the December BR mirror."""
from html.parser import HTMLParser
import re

MENU_RECORDS = {
    'rec1728108931', 'rec1729227991', 'rec1745536501',
    'rec1751314071', 'rec2056188821', 'rec1915349491', 'rec2807455401',
}


class MenuSpans(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.lines = [0] + [m.end() for m in re.finditer('\n', source)]
        self.depth, self.active, self.spans = 0, [], []
        self.feed(source)

    def position(self):
        row, col = self.getpos()
        return self.lines[row - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag != 'div':
            return
        if dict(attrs).get('id') in MENU_RECORDS:
            self.active.append((self.depth, self.position()))
        self.depth += 1

    def handle_endtag(self, tag):
        if tag != 'div':
            return
        self.depth -= 1
        if self.active and self.active[-1][0] == self.depth:
            _, start = self.active.pop()
            self.spans.append((start, self.source.index('>', self.position()) + 1))


def enhance_navigation(source):
    # Do not rename VIP packages, breadcrumbs, scripts, or metadata elsewhere.
    for start, end in sorted(MenuSpans(source).spans, reverse=True):
        record = source[start:end]
        record = record.replace('VIP-программы', 'Программы').replace('ВИП-программы', 'Программы')
        source = source[:start] + record + source[end:]
    source = source.replace(
        '<figcaption>Вечером над водой пар</figcaption>',
        '<figcaption>Бассейн зимой +28…30 °C</figcaption>',
    )
    return source
