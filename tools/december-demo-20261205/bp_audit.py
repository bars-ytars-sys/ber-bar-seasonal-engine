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


REVIEWS = 'https://yandex.ru/maps/org/barskiye_polya/218830724182/reviews/'
TOP30 = '<div class="bp-hero__medal" title="ТОП-30 отелей по версии Cuva Travel"><strong class="bp-hero__top30">ТОП-30 отелей</strong><small>по версии Cuva Travel</small></div>'
PATCHES = [
    # First screen is right in the HTML itself: no text swap after load, nothing jumps on phones (owner 08.12).
    ("'3': ['Зима', 'в своём домике']", "'3': ['Свой дом в лесу,', 'в часе от Москвы']"),
    ('<p class="bp-calm__title">Зимняя сказка <span class="bp-calm__accent bp-calm__accent--lit">в лесу</span></p>',
     '<p class="bp-calm__title" data-audit="1">Свой дом в лесу, <span class="bp-calm__accent bp-calm__accent--lit">в часе от Москвы</span></p>'),
    ('<p class="bp-calm__lead">Тулупы и валенки бесплатно по запросу при заселении. <span class="bp-calm__lead-more">Около часа от Москвы по Новорижскому шоссе.</span></p>',
     '<p class="bp-calm__lead">15 уютных домов на 2–6 гостей. У каждого — мангал и банный чан<span class="bp-calm__lead-more">, в отдельных — своя баня и закрытая территория</span>. Будни — от 8\u00a0000\u00a0₽ за ночь, <b class="aud-lead-hl">завтраки включены</b>.<span class="bp-calm__lead-more"> Новорижское шоссе.</span></p>'
     f'<a class="aud-hero-rating" href="{REVIEWS}" target="_blank" rel="noopener"><b>★ 5,0</b> · 636 оценок на Яндексе</a>'),
    ('<span class="bp-calm__booking-full">Проверить даты и забронировать</span><span class="bp-calm__booking-short">Выбрать даты</span>',
     '<span class="bp-calm__booking-full">Цены на мои даты</span><span class="bp-calm__booking-short">Цены на мои даты</span>'),
    ('<div class="bp-calm__awards" aria-label="Преимущества и признание">',
     '<div class="bp-calm__awards" aria-label="Преимущества и признание" data-audit="1">'
     f'<a class="bp-hero__medal aud-rating" href="{REVIEWS}" target="_blank" rel="noopener"><strong>★ 5,0</strong><small>636 оценок на Яндексе</small></a>'),
    (TOP30, ''),
    ('<a href="https://barskie-polya.ru/split" class="bp-hero__medal"',
     '<span class="bp-hero__medal aud-cancel"><strong>Отмена</strong><small>бесплатно за 7 дней</small></span><a href="https://barskie-polya.ru/split" class="bp-hero__medal"'),
    # Owner 08.12: «Хорошее место» three years in a row.
    ('class="bp-hero__medal" aria-label="Хорошее место Яндекса, 2026"', 'class="bp-hero__medal aud-good" aria-label="Хорошее место Яндекса 2024, 2025 и 2026"'),
    ('<strong>Хорошее место</strong><small>2026</small>', '<strong>Хорошее место</strong><small>2024 · 2025 · 2026</small>'),
    # Corner pop-up removed (owner 08.12: «убери попап», most guests are on phones).
    ('<link rel="stylesheet" href="bp-corner-promo.css?v=e316c6ad2b">', ''),
    ('<script defer src="bp-corner-promo.js?v=5ac89b72f9"></script>', ''),

    ("'Выберите даты, чтобы узнать стоимость'",
     "(window.BPAuditPrice&&window.BPAuditPrice(h))||'Выберите даты, чтобы узнать стоимость'"),
    ("matchMedia('(max-width: 600px)').matches?2:3", "matchMedia('(max-width: 600px)').matches?4:6"),
    ("'Цена за двоих. Итог — при бронировании.'",
     "'Цена за двоих. Чан и баня — по желанию. Бесплатная отмена за 7 дней, даты можно перенести.'"),
    ("'Итоговая стоимость — для вашего состава гостей при бронировании.'",
     "'Итог — для вашего состава гостей. Чан и баня — по желанию. Бесплатная отмена за 7 дней, даты можно перенести.'"),
    # Valeria 08.12 20:27–20:45: New Year is sold out; the card sells the January holidays, her text word for word.
    ('<h3 class="bo-t">Новый год и каникулы</h3> <p class="bo-d">Новый год в лесу с 31 декабря по 3 января и семейные каникулы с 3 по 11 января.</p>',
     '<h3 class="bo-t">Новогодние каникулы</h3> <p class="bo-d">Продлите новогоднюю сказку всей семьёй! Снежные прогулки, лесная горка и уютные вечера в домике — проведите январские каникулы с праздничным настроением с 3 по 11 января. 🎄</p>'),
    # «Свободные дома» opens Bnovo already on 5–7 January (3–4 January is full); New Year → waiting list in Telegram.
    ('<p class="bo-availability">Проверьте наличие домов на эти даты</p> <div class="bo-actions"><a class="bo-btn" href="https://barskie-polya.ru/new-year">Даты заездов и программа</a> <a class="bo-new-year-houses" href="https://barskie-polya.ru/new-year#%D0%B4%D0%BE%D0%BC%D0%B0">Посмотреть все 15 домов →</a></div>',
     '<div class="bo-actions"><a class="bo-btn" href="https://barskie-polya.ru/booking?dfrom=2027-01-05&amp;dto=2027-01-07&amp;adults=2&amp;scroll_to_rooms=1">Свободные дома</a>'
     '<div class="aud-ny-wait"><span>Новый год забронирован</span><a class="aud-btn-ghost bo-btn" href="https://t.me/bazabarskie_polya" target="_blank" rel="noopener">В лист ожидания</a></div></div>'),
    # Owner video 08.12 (2:41–2:43): two décor photos out of the «Досуг» gallery (Valentine décor and balloons).
    ('<button type="button" class="bp-media__slide" aria-label="Увеличить фото: Досуг в Барских полях — фото 10"><img src="https://static.tildacdn.com/tild3864-6334-4133-a436-646264306531/photo_2025-02-12_17-.jpg" alt="Досуг в Барских полях — фото 10" width="1280" height="853" loading="lazy"></button><button type="button" class="bp-media__slide" aria-label="Увеличить фото: Досуг в Барских полях — фото 11"><img src="https://static.tildacdn.com/tild6331-6331-4932-a163-393939626335/image_76_1_1.jpg" alt="Досуг в Барских полях — фото 11" width="1280" height="853" loading="lazy"></button></div><div class="bp-media__controls"><button type="button" data-bp-prev aria-label="Предыдущее фото">‹</button><span class="bp-media__counter" aria-live="off">1 / 11',
     '</div><div class="bp-media__controls"><button type="button" data-bp-prev aria-label="Предыдущее фото">‹</button><span class="bp-media__counter" aria-live="off">1 / 9'),
    # Owner video 08.12 (2:17): a photo of the lit alley for the Tchaikovsky text.
    ('<div class="bp-about__history"><h3>',
     '<div class="bp-about__history"><img class="aud-alley" src="https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/demo/assets/bp-winter-20261124/holiday-decor-walkway-portrait.webp" alt="Аллея с гирляндами в зимнем лесу Барских полей" width="832" height="1248" loading="lazy" decoding="async"><h3>'),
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
