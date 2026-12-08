"""BP-AUDIT-RELEASE: Tilda package for barskie-polya.ru (home page), built from the demo files.

Writes:
  ~/BerBar-channel/materials/bp-audit-release-20261208/code/01-home-new-T123-audit.html  (one T123 at the bottom of the home page)
  prevyu/lid/december-offers-20261203/bp-audit-prodsim.html  (bp.html + the same 4 planner replacements + that T123: what prod will look like)
Run from the repo root.
"""
from pathlib import Path
D = Path('prevyu/lid/december-offers-20261203')
OUT = Path.home() / 'BerBar-channel/materials/bp-audit-release-20261208'
css = (D / 'bp-audit.css').read_text(encoding='utf-8')
js = (D / 'bp-audit.js').read_text(encoding='utf-8')
assert '</script' not in js and '</style' not in css
t123 = ('<!-- BP-AUDIT-RELEASE-20261208 · главная barskie-polya.ru · один блок T123 в самом низу страницы. -->\n'
        f'<style id="bp-audit">\n{css}</style>\n<script id="bp-audit-js">\n{js}</script>\n')
# Planner block rec5032383501: exact replacements (each occurs once on the live page).
PLANNER = [
    ("'Выберите даты, чтобы узнать стоимость'",
     "(window.BPAuditPrice&&window.BPAuditPrice(h))||'Выберите даты, чтобы узнать стоимость'"),
    ("matchMedia('(max-width: 600px)').matches?2:3", "matchMedia('(max-width: 600px)').matches?4:6"),
    ("'Цена за двоих. Итог — при бронировании.'",
     "'Цена за двоих. Чан и баня — по желанию. Бесплатная отмена за 7 дней, даты можно перенести.'"),
    ("'Итоговая стоимость — для вашего состава гостей при бронировании.'",
     "'Итог — для вашего состава гостей. Чан и баня — по желанию. Бесплатная отмена за 7 дней, даты можно перенести.'"),
]
(OUT / 'code').mkdir(parents=True, exist_ok=True)
(OUT / 'code/01-home-new-T123-audit.html').write_text(t123, encoding='utf-8')
src = (D / 'bp.html').read_text(encoding='utf-8')
for a in ['<link rel="stylesheet" href="bp-corner-promo.css?v=e316c6ad2b">', '<script defer src="bp-corner-promo.js?v=5ac89b72f9"></script>']:
    src = src.replace(a, '')  # demo-only, not on prod
for a, b in PLANNER:
    assert src.count(a) == 1, a
    src = src.replace(a, b)
src = src.replace('<head>', '<head><meta name="robots" content="noindex,nofollow,noarchive">', 1)
i = src.rindex('<footer')  if '<footer' in src else src.rindex('</body>')
src = src.replace('</body>', t123 + '</body>', 1)
(D / 'bp-audit-prodsim.html').write_text(src, encoding='utf-8')
(OUT / 'planner-replacements.txt').write_text('\n\n'.join(f'НАЙТИ:\n{a}\nЗАМЕНИТЬ НА:\n{b}' for a, b in PLANNER) + '\n', encoding='utf-8')
print('ok', len(t123))
