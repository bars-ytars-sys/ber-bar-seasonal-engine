"""Build bp-audit.html (БП demo after the site audit, 08.12) from bp.html.

bp-audit.html = bp.html + bp-audit.css/js + a few literal patches in the date planner:
weekday prices on house cards before dates, 6 cards (4 on phones), terms under the price.
Run from the repo root: python3 tools/december-demo-20261205/bp_audit.py
"""
import hashlib
from pathlib import Path

D = Path('prevyu/lid/december-offers-20261203')
src = (D / 'bp.html').read_text(encoding='utf-8')


def ver(name):
    return hashlib.sha1((D / name).read_bytes()).hexdigest()[:10]


PATCHES = [
    ("'Выберите даты, чтобы узнать стоимость'",
     "(window.BPAuditPrice&&window.BPAuditPrice(h))||'Выберите даты, чтобы узнать стоимость'"),
    ("matchMedia('(max-width: 600px)').matches?2:3", "matchMedia('(max-width: 600px)').matches?4:6"),
    ("'Цена за двоих. Итог — при бронировании.'",
     "'Цена за двоих. Чан и баня — по желанию. Бесплатная отмена за 7 дней, даты можно перенести.'"),
    ("'Итоговая стоимость — для вашего состава гостей при бронировании.'",
     "'Итог — для вашего состава гостей. Чан и баня — по желанию. Бесплатная отмена за 7 дней, даты можно перенести.'"),
    ('</head>', f'<link rel="stylesheet" href="bp-audit.css?v={ver("bp-audit.css")}"></head>'),
    ('</body>', f'<script defer src="bp-audit.js?v={ver("bp-audit.js")}"></script></body>'),
]
out = src
for old, new in PATCHES:
    assert out.count(old) == 1, old
    out = out.replace(old, new)
out = out.replace('<meta name="robots" content="noindex,nofollow,noarchive">', '', 1)
out = out.replace('<head>', '<head><meta name="robots" content="noindex,nofollow,noarchive">', 1)
(D / 'bp-audit.html').write_text(out, encoding='utf-8')
print('bp-audit.html', len(out))
