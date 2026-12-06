"""Restore the approved photo directory on the current /vip-programmy mirror.

Composition source: 8328bee24e0ad4cff0edb5c751848ffd3ba29dec,
prevyu/lid/br-winter-20261120/vip-programmy/index.html and
local-redesign/br-winter-20261120/home_review.py:add_events_to_programs.
Only the directory record and its breadcrumb change; the current document,
popup records, forms, footer, booking guards and samovar fragment are retained.
Call enhance_programs(t) only for the ecobr.ru/vip-programmy mirror, after
inserting br-samovar-programs.html and before writing the output HTML.
"""
from pathlib import Path
from html import escape, unescape
from html.parser import HTMLParser
import hashlib
import re

PARTS = Path(__file__).parent
OUT = PARTS.parents[1] / 'prevyu/lid/december-offers-20261203'
ASSET_BASE = 'https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/prevyu/lid/december-offers-20261203/'
PHOTO_BASE = 'https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/prevyu/lid/br-winter-20261120/br-assets/'


class _Span(HTMLParser):
    def __init__(self, source, predicate):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.predicate = predicate
        self.lines = [0] + [m.end() for m in re.finditer('\n', source)]
        self.start = None
        self.depth = 0
        self.result = None
        self.feed(source)

    def _pos(self):
        row, col = self.getpos()
        return self.lines[row - 1] + col

    def handle_starttag(self, tag, attrs):
        if self.result:
            return
        if self.start is None:
            if not self.predicate(tag, dict(attrs)):
                return
            self.start, self.tag = self._pos(), tag
        if tag == self.tag:
            self.depth += 1

    def handle_endtag(self, tag):
        if self.start is None or self.result or tag != self.tag:
            return
        self.depth -= 1
        if self.depth == 0:
            self.result = (self.start, self.source.index('>', self._pos()) + 1)


def _span(source, identifier):
    result = _Span(source, lambda _, attrs: attrs.get('id') == identifier).result
    assert result, 'Missing current program record: ' + identifier
    return result


def _native_text(record, element_id):
    span = _Span(record, lambda _, attrs: attrs.get('data-elem-id') == element_id).result
    assert span, 'Missing current VIP text: ' + element_id
    fragment = record[span[0]:span[1]]
    fragment = re.sub(r'<br\s*/?>', ' ', fragment, flags=re.I)
    return escape(unescape(re.sub(r'<[^>]+>', '', fragment)).strip())


def _native_link(record, element_id):
    span = _Span(record, lambda _, attrs: attrs.get('data-elem-id') == element_id).result
    assert span, 'Missing current VIP link: ' + element_id
    href = re.search(r'<a\b[^>]*\bhref=([\'"])(.*?)\1', record[span[0]:span[1]], re.S)
    assert href, element_id
    return escape(unescape(href[2]), quote=True)


def _popup_photo(source, record_id):
    a, b = _span(source, record_id)
    photo = re.search(r'\bdata-original=([\'"])(https?://.*?)\1', source[a:b], re.S)
    assert photo, 'Missing current program photograph: ' + record_id
    return escape(unescape(photo[2]), quote=True)


def enhance_programs(html):
    """Return the current source with J/L/M/K applied; safe to call twice."""
    if 'id="br-programs-hub"' in html:
        return html
    a, b = _span(html, 'rec1750245051')
    native = html[a:b]
    sa, sb = _span(html, 'br-samovar-programs')
    samovar = html[sa:sb]
    replacements = {
        '{{PHOTOS}}': PHOTO_BASE,
        '{{SAMOVAR}}': samovar,
        '{{VIP_DATE}}': _native_text(native, '1766316152841'),
        '{{VIP_RESET}}': _native_text(native, '1766931402449000006'),
        '{{VIP_INTRO}}': _native_text(native, '1766316152813'),
        '{{VIP_TAG}}': _native_text(native, '1766345915826000002'),
        '{{VIP_DATE_LINK}}': _native_link(native, '1766316569587'),
        '{{VIP_RESET_LINK}}': _native_link(native, '1766931402449000004'),
        '{{ROMANTIC_PHOTO}}': _popup_photo(html, 'rec1764012391'),
        '{{GIRLPARTY_PHOTO}}': _popup_photo(html, 'rec2464409551'),
        '{{FLOATING_PHOTO}}': _popup_photo(html, 'rec1763998101'),
        '{{PARENIE_PHOTO}}': _popup_photo(html, 'rec1763424451'),
        '{{MASSAGE_PHOTO}}': _popup_photo(html, 'rec1763970391'),
    }
    hub = (PARTS / 'programs-hub.html').read_text()
    for before, after in replacements.items():
        hub = hub.replace(before, after)
    assert '{{' not in hub
    # Reverse-order splices preserve every byte outside these two records.
    for start, end, value in sorted([(a, b, hub), (sa, sb, '')], reverse=True):
        html = html[:start] + value + html[end:]
    ca, cb = _span(html, 'rec2122034881')
    crumb = re.sub(r'>ВИП-программы</a>', '>Программы</a>', html[ca:cb], flags=re.I)
    html = html[:ca] + crumb + html[cb:]
    resources = ''
    for name in ['br-programs-hub.css', 'br-programs-hub.js']:
        stamp = hashlib.sha256((OUT / name).read_bytes()).hexdigest()[:12]
        url = ASSET_BASE + name + '?v=' + stamp
        resources += ('<link rel="stylesheet" href="' + url + '">') if name.endswith('.css') else ('<script defer src="' + url + '"></script>')
    # Current BR mirrors already include these; raw-source integration also works.
    for name in ['br-brand-fonts.css', 'br-samovar.css', 'br-samovar-programs.css', 'br-samovar-programs.js']:
        if name not in html:
            url = ASSET_BASE + name
            resources += ('<link rel="stylesheet" href="' + url + '">') if name.endswith('.css') else ('<script defer src="' + url + '"></script>')
    html = html.replace('</head>', resources + '</head>', 1)
    return html
