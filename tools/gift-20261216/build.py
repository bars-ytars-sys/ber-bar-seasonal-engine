"""Build only prevyu/lid/gift-2026. Optional input directory: {br,bp}-{,special}.html."""
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.request import urlopen

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parents[1]
LID = ROOT / "prevyu/lid"
OUT = LID / "gift-2026"
ASSETS = "https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/"
WINTER = "demo/assets/bp-winter-runtime-20261120/winter-3323ccb8e60ae370.js"
BR = "br-winter-20261120/certificate"
BP = "bp-certificate-order"
BR_URL = ASSETS + "prevyu/lid/" + BR + "/?site=ecobr"
BP_URL = ASSETS + "prevyu/lid/" + BP + "/index.html?v=7059609"
ORDER = "./order/"
IMAGE = {"br": "prevyu/lid/br-winter-20261120/br-assets/cert-art-panorama-holiday.webp",
         "bp": "demo/assets/bp-winter-20261124/certificates/barskie-polya-winter.webp"}
LOGO = {"br": "prevyu/lid/br-winter-20261120/br-assets/brand-logo.svg",
        "bp": "demo/assets/bp-winter-20261124/certificates/barskie-polya-logo.svg"}
HOSTS = {"br": "https://ecobr.ru", "bp": "https://barskie-polya.ru"}


def one(s, old, new):
    if s.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old[:64]}, found {s.count(old)}")
    return s.replace(old, new)


def source(site, route):
    if len(sys.argv) > 1:
        raw = (Path(sys.argv[1]) / f"{site}-{route}.html").read_bytes()
    else:
        raw = urlopen(HOSTS[site] + "/" + route, timeout=25).read()
    print(site, route or "home", hashlib.sha256(raw).hexdigest())
    # Carry the previous approved BP demo forward without writing to that demo.
    if site == "bp" and not route:
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "bp.html"
            src.write_bytes(raw)
            build = Path(tmp) / "tools/bp-short-form-20261215"
            shutil.copytree(TOOLS.parent / build.name, build)
            subprocess.run([sys.executable, build / "build.py", src], check=True)
            return (Path(tmp) / "prevyu/lid/bp-short-form/index.html").read_text()
    return raw.decode()


def banner(site):
    ny = '<a class="gc-holiday" href="https://ecobr.ru/new-year">Новогодние заезды →</a>' if site == "br" else ""
    return f'''<section id="gift" class="gc-{site}" aria-labelledby="gc-title">
  <div class="gc-inner">
    <div class="gc-art" aria-hidden="true">
      <div class="gc-print">
        <img class="gc-picture" src="{ASSETS + IMAGE[site]}" alt="" width="840" height="480" decoding="async">
        <div class="gc-foot"><img src="{ASSETS + LOGO[site]}" alt=""><span>10&nbsp;000&nbsp;₽</span></div>
      </div>
    </div>
    <div class="gc-info">
      <div class="gc-kicker"><span>−20%</span> Подарочный сертификат</div>
      <h2 id="gc-title">Подарите отдых<br>на Новый год</h2>
      <p>Сертификат на&nbsp;10&nbsp;000&nbsp;₽ <strong>за&nbsp;8&nbsp;000&nbsp;₽</strong></p>
      <div class="gc-links"><a class="gc-buy" href="{ORDER}">Оформить сертификат</a>{ny}</div>
    </div>
  </div>
</section>'''


def bp_holidays(h):
    # The card is cloned after load. Set the destination and label together before cloning.
    h = one(h, 'Продлите новогоднюю сказку всей семьёй! Снежные прогулки, лесная горка и уютные вечера в домике — проведите январские каникулы с праздничным настроением с 3 по 11 января. 🎄',
            'С 6 по 11 января вас ждут прогулки по зимнему лесу, катание с горки и уютные вечера в домике. В отдельные дни можно приехать на одну ночь.')
    return one(h, 'dfrom=2027-01-05&amp;dto=2027-01-07&amp;adults=2&amp;scroll_to_rooms=1">Свободные дома</a>',
               'dfrom=2027-01-06&amp;dto=2027-01-08&amp;adults=2&amp;scroll_to_rooms=1">Свободные дома с 6 января</a>')


def scripts():
    # Keep both production runtimes untouched. The copies see the original route.
    for site, path in [("br", "w.js"), ("bp", WINTER)]:
        js = (ROOT / path).read_text().replace("location.pathname", "window.giftRoute.pathname")
        if site == "br":
            js = js.replace("location.hostname", "window.giftRoute.hostname")
            js = one(js, BR_URL, ORDER).replace("'/special', 'Специальные предложения'", "'./special.html', 'Специальные предложения'")
            js = js.replace("[certificate, 'Подарочный сертификат']", "[certificate, 'Сертификат −20%']")
        else:
            # This demo sets its own dates, so omit the old Jan 8 link rewriter.
            start = js.index("// Каникулы (Валерия 10.12)")
            end = js.index("// Новогоднее убранство домов", start)
            js = js[:start] + js[end:]
            js = one(js, "A + 'prevyu/lid/bp-certificate-order/index.html?v=7059609'", repr(ORDER))
            js = one(js, "Подарите отдых в «Барских полях». Выберите оформление и номинал сертификата.",
                     "Подарите отдых на Новый год. <strong>Сертификат на&nbsp;10&nbsp;000&nbsp;₽ за&nbsp;8&nbsp;000&nbsp;₽.</strong>")
            js = one(js, "'Подробнее про сертификат'", "'Оформить сертификат'")
            js = js.replace("certificates/certificate-winter-morning-20261125.webp", "certificates/barskie-polya-winter.webp")
        (OUT / f"{site}.js").write_text(js)


def mirror(site, route):
    original = HOSTS[site]
    h = source(site, route)
    if site == "br":
        h = one(h, "//" + ASSETS.split("//")[1] + "w.js", "../br.js")
        if not route:
            start = h.index('<style id="br-newyear-gift-20261206">')
            end = h.index('<section class="brh brh-section brh-section--offers"', start)
            h = h[:start] + banner(site) + h[end:]
            h = one(h, "const ny = $('#br-home-newyear')", "const ny = $('#gift')")
            h = one(h, "[offers, cards, houseBlock, scenarios(), ny, activities]", "[ny, offers, cards, houseBlock, scenarios(), activities]")
        else:
            h = one(h, 'href="' + BR_URL + '" target="_blank" rel="noopener">Выбрать сертификат',
                    'href="./order/">Оформить сертификат')
            h = one(h, 'Выберите номинал, оформление под повод и укажите имя получателя.',
                    'Подарите отдых на Новый год. <strong>Сертификат на&nbsp;10&nbsp;000&nbsp;₽ за&nbsp;8&nbsp;000&nbsp;₽.</strong> Выберите оформление и добавьте поздравление.')
            h = one(h, 'aria-hidden="true">Сертификат на отдых', 'aria-hidden="true">−20%')
    else:
        h = h.replace(ASSETS + WINTER, "../bp.js").replace(BP_URL, ORDER)
        h = one(h, 'href="#certificate"', 'href="./order/"')
        h = one(h, '>Подарочные сертификаты</span>', '>Сертификат −20%</span>')
        if not route:
            h = bp_holidays(h)
            # Keep the panel outside the record cloned for the separate holiday offer.
            h = one(h, '<div id="rec4596018801"', banner(site) + '<div id="rec4596018801"')
            h = one(h, "if (offersRec) heroRec.after(offersRec);",
                    "if (offersRec) heroRec.after(document.getElementById('gift'), offersRec);")
    h = re.sub(r'<script\b[^>]*>.*?</script>', lambda m: "" if any(k in m[0] for k in ("mc.yandex.ru/metrika/", "tildastatscript", "widget.reservationsteps.ru/js/bnovo.js", "Bnovo_Widget.init(")) else m[0], h, flags=re.I|re.S)
    # The booking frame is not allowed in a demo. Use the existing external fallback.
    h = h.replace('class="brh-booking__panel" data-widget-state="loading"', 'class="brh-booking__panel" data-widget-state="failed"')
    h = re.sub(r'<noscript>[^<]*<div>[^<]*<img[^>]*mc\.yandex\.ru[^>]*>.*?</noscript>', '', h, flags=re.I|re.S)
    h = h.replace('window.location.pathname', 'location.pathname').replace('location.pathname', 'window.giftRoute.pathname')
    h = re.sub(r'\b(href|src|poster)=(["\'])/(?!/)', r'\1=\2' + original + '/', h)
    for quote in ("'", '"'):
        for suffix, target in [("/special", "./special.html"), ("/", "./")]:
            h = h.replace('href=' + quote + original + suffix + quote, 'href=' + quote + target + quote)
    # Scope the CSP to these static mirrors. Keep legacy forms, counters and booking frames inert.
    guard = f'''<script>window.giftRoute=new URL("{original}/{route}");</script>
<link rel="stylesheet" href="../gift.css">
<script defer src="../routes.js"></script>'''
    if 'http-equiv="Content-Security-Policy"' not in h:
        guard += """<meta name="robots" content="noindex,nofollow,noarchive">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="form-action 'none'; connect-src 'none'; frame-src 'none'; object-src 'none'; img-src 'self' https://*.maps.yandex.net https://yastatic.net/s3/front-maps-static/ data: blob: https://*.tildacdn.com https://*.tildacdn.info https://bars-ytars-sys.github.io https://barskie-polya.ru https://ecobr.ru; script-src 'self' https://api-maps.yandex.ru https://yastatic.net/s3/front-maps-static/ 'unsafe-inline' 'unsafe-eval' https://*.tildacdn.com https://neo.tildaapi.com https://bars-ytars-sys.github.io">
<script>document.addEventListener('submit',e=>{e.preventDefault();e.stopImmediatePropagation()},true)</script>"""
        h = one(h, '<title>', '<title>Демо · ')
    else:
        h = h.replace('script-src https:', "script-src 'self' https:")
    h = one(h, '<meta charset="utf-8" />', '<meta charset="utf-8" />' + guard)
    assert 'id="gift"' in h or route
    assert BP_URL not in h and BR_URL not in h
    h = re.sub(r"[ \t]+$", "", h, flags=re.MULTILINE)
    (OUT / site / ('special.html' if route else 'index.html')).write_text(h)


def order(site):
    source_dir = LID / (BR if site == "br" else BP)
    dest = OUT / site / "order"
    dest.mkdir(parents=True, exist_ok=True)
    relative = "../../../" + source_dir.relative_to(LID).as_posix() + "/"
    html = (source_dir / "index.html").read_text()
    js = (source_dir / "order.js").read_text()
    # Use original assets and photo options. Never change the live order or the PDF.
    html = one(html, '<title>', '<title>Демо · ')
    html = one(html, 'href="order.css', f'href="{relative}order.css')
    html = one(html, '</head>', '<link rel="stylesheet" href="../../order.css">\n</head>')
    html = re.sub(r'(<section class="intro"[^>]*>\s*<h1.*?</h1>)\s*<p>.*?</p>', r'\1\n      <p>Выберите оформление и укажите имя получателя. В демо можно проверить заявку без отправки.</p>', html)
    js = js.replace("from './photos.js", "from '" + relative + "photos.js")
    if site == 'br':
        html = one(html, '<button class="br-winter-primary" type="submit" id="send-request" disabled>Оставить заявку</button>',
                   '<div class="gc-total"></div><button class="br-winter-primary" type="submit" id="send-request" disabled>Проверить заявку</button>')
        html = one(html, 'Менеджер уточнит условия покупки в Telegram. В черновике сохранятся выбранный номинал, фото и поздравление.',
                   'В демо можно проверить текст заявки. Отправка и оплата отключены.')
        html = html.replace('../br-assets/', '../../../br-winter-20261120/br-assets/')
        html = html.replace('href="../doma/"', 'href="https://ecobr.ru/doma"').replace('href="../new-year/"', 'href="https://ecobr.ru/new-year"')
        html = html.replace('data-photo="cert-art-bariloche-morning" checked', 'data-photo="cert-art-bariloche-morning"')
        html = one(html, 'data-photo="cert-art-panorama-holiday"', 'data-photo="cert-art-panorama-holiday" checked')
        html = html.replace('cert-art-bariloche-morning.webp', 'cert-art-panorama-holiday.webp').replace('Барилоче · Зимнее утро','Панорама · Новогодние огни')
        js = js[:js.index('if (new URLSearchParams(location.search)')] + js[js.index('for (const [id, title]'):]
        js = js.replace('radio.checked = gallery.childElementCount === 0;', "radio.checked = id === order.querySelector('[name=occasion]:checked').dataset.photo;")
        html = html.replace('            <p class="hint">Отправьте черновик менеджеру в чате «Берёзовая роща» и сохраните номер заявки.</p>', '')
    else:
        html = html.replace('../../../demo/assets/', '../../../../../demo/assets/')
        html = one(html, '<div class="brand">', '<a href="../" aria-label="Барские поля, главная" class="brand">')
        html = one(html, '</div>\n      <a class="contact"', '</a>\n      <a class="contact"')
        html = html.replace('          <p class="hint">Сумму к оплате подтвердит менеджер.</p>', '')
    html = html.replace('</fieldset>', '<div class="gc-total" aria-live="polite"></div>\n        </fieldset>', 1)
    html = re.sub(r'<button ([^>]*id="send-request"[^>]*)>.*?</button>\s*<p class="hint">.*?</p>',
                  r'<div class="gc-total"></div>\n          <button \1>Проверить заявку</button>\n          <p class="hint">Демо. Заявка не отправляется, оплата не списывается.</p>', html)
    html = re.sub(r'\s*<a id="open-chat".*?</a>', '', html)
    js = re.sub(r"const telegram = .*?;\n", "", js)
    js = one(js, 'const selectedPhoto = order.elements.photo.value;', '''const selectedPhoto = order.elements.photo.value;
  const promo = amount === 10000;
  for (const el of document.querySelectorAll('.gc-total')) {
    el.classList.toggle('gc-off', !promo);
    el.innerHTML = promo
      ? '<span>К оплате <b>8&nbsp;000&nbsp;₽</b></span><small>Скидка 20% · Выгода 2&nbsp;000&nbsp;₽</small>'
      : 'Скидка 20% действует на номинал 10 000 ₽. Для других сумм цену уточнит менеджер.';
  }''')
    js = js.replace("'Сумма к оплате: уточнить у менеджера.',", "amount === 10000 ? 'Сумма к оплате: 8 000 ₽ (скидка 20%).' : 'Сумма к оплате: уточнить у менеджера.',")
    js = js.replace("'Заявка на подарочный сертификат", "'[ДЕМО] Заявка на подарочный сертификат")
    js = js[:js.index('  const link = new URL(telegram)')] + """  get('request-fallback').scrollIntoView({block: 'center'});
""" + js[js.index('\n});', js.index('  chat.click();')):]
    assert html.count('class="gc-total"') == 2 and 'Проверить заявку' in html
    assert 'open-chat' not in html and 'telegram' not in js and 'Сумма к оплате: 8 000' in js
    (dest / "index.html").write_text(html)
    (dest / "order.js").write_text(js)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True, parents=True)
    scripts()
    for site in HOSTS:
        order(site)
        for route in ["", "special"]:
            mirror(site, route)
