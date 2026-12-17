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


RULES = '''<details class="gc-rules">
  <summary>Условия предложения</summary>
  <ul>
    <li>Сертификат активируется через <b>7 календарных дней после покупки</b>. Бронировать с ним можно только после активации.</li>
    <li>Сертификат действует только на новые бронирования. Оплатить им существующую бронь полностью или частично нельзя.</li>
    <li>Если отменить бронь и оформить её заново на тех же гостей и те же даты, применить сертификат не получится.</li>
    <li>Сертификатом можно оплатить проживание и дополнительные услуги. Если заказ дороже номинала, гость доплачивает разницу.</li>
    <li>Предложение не суммируется с другими акциями и скидками.</li>
  </ul>
</details>'''


def banner(site):
    return f'''<section id="gift" class="gc-{site}" aria-labelledby="gc-title">
  <div class="gc-inner">
    <div class="gc-art" aria-hidden="true">
      <div class="gc-print">
        <img class="gc-picture" src="{ASSETS + IMAGE[site]}" alt="" width="840" height="480" decoding="async">
        <div class="gc-foot"><img src="{ASSETS + LOGO[site]}" alt=""><span>20&nbsp;000&nbsp;₽</span></div>
      </div>
    </div>
    <div class="gc-info">
      <div class="gc-kicker"><span>−15%</span> Подарочный сертификат</div>
      <h2 id="gc-title">Подарите отдых<br>на Новый год</h2>
      <p>Сертификат на&nbsp;20&nbsp;000&nbsp;₽ <strong>за&nbsp;17&nbsp;000&nbsp;₽</strong></p>
      <div class="gc-links"><a class="gc-buy" href="{ORDER}">Оформить сертификат</a></div>
      {RULES}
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
            js = js.replace("[certificate, 'Подарочный сертификат']", "[certificate, 'Сертификаты']")
        else:
            # This demo sets its own dates, so omit the old Jan 8 link rewriter.
            start = js.index("// Каникулы (Валерия 10.12)")
            end = js.index("// Новогоднее убранство домов", start)
            js = js[:start] + js[end:]
            js = one(js, "A + 'prevyu/lid/bp-certificate-order/index.html?v=7059609'", repr(ORDER))
            js = one(js, "Подарите отдых в «Барских полях». Выберите оформление и номинал сертификата.",
                     "Подарите отдых на Новый год. <strong>Сертификат на&nbsp;20&nbsp;000&nbsp;₽ за&nbsp;17&nbsp;000&nbsp;₽.</strong>")
            js = one(js, "'Подробнее про сертификат'", "'Оформить сертификат'")
            js = js.replace("certificates/certificate-winter-morning-20261125.webp", "certificates/barskie-polya-winter.webp")
        (OUT / f"{site}.js").write_text(js)


def bp_share(h):
    # This mirror has its own form guard. Only let the local date picker
    # handle submit. No form destinations, frames or tracking endpoints.
    calendar = "https://public-api.reservationsteps.ru/v1/api/"
    h = one(h, "connect-src 'none';", f"connect-src {calendar}closed_dates_with_reasons {calendar}min_prices;")
    h = one(h, 'if(e.target.id!=="bp-fast-form")e.stopImmediatePropagation()',
            'if(!e.target.matches("#bp-fast-form, #bb-stay .bpds-form"))e.stopImmediatePropagation()')
    h = one(h, " const hasLinkedSelection = Boolean(returning || activeHouse);",
            (TOOLS / 'bp-share.js').read_text() + ' const hasLinkedSelection = Boolean(returning || activeHouse || sharedTrip);')
    h = one(h, "  tripDialog=section.querySelector('#bpds-trip-calendar');",
            "  showShare=mountShare();\n  tripDialog=section.querySelector('#bpds-trip-calendar');")
    # The dated view used to include unresolved calendars in the number of matches.
    h = one(h, 'list=dated&&!results?[]:selected(),',
            "list=dated?all.filter(h=>results?.get(h.id)?.status==='available'):all,")
    h = one(h, "Для части домов доступность и точная цена уточнятся на следующем шаге. Их можно проверить кнопкой «К бронированию».",
            "Для части домов не удалось проверить наличие. Повторите поиск или откройте «Все варианты и цены на эти даты».")
    h = one(h, "${list.length===1?'вариант':'вариантов'}",
            "${list.length===1?'вариант':list.length>=2&&list.length<=4?'варианта':'вариантов'}")
    h = one(h, "a+' лет').join(', ')", "a+(a===1?' год':a<5?' года':' лет')).join(', ')")
    h = one(h, "  const general=section.querySelector('.bpds-all-options');",
            "  showShare(dated && list.length > 0);\n"
            "  const general=section.querySelector('.bpds-all-options');")
    h = one(h, "  render();if(mode==='dates'&&hasDates())search();if(['#bb-stay','#houses'].includes(location.hash))section.scrollIntoView();",
            """  render();
  if (sharedTrip && !returning) showError('Эти даты или состав гостей уже недоступны. Выберите новые параметры.');
  if (mode==='dates' && hasDates()) search(false);
  if (['#bb-stay','#houses'].includes(location.hash)) section.scrollIntoView();""")
    h = one(h, ' function clearResults(){requestVersion++;',
            ' function clearResults(){syncSelectionURL(null);requestVersion++;')
    h = one(h, ' async function search(){', ' async function search(updateAddress=true){')
    h = one(h, '  searching=true;results=null;limit=6;',
            '  if (updateAddress) syncSelectionURL(selectionURL());\n  searching=true;results=null;limit=6;')
    # Retry only calendars that failed to load, never unavailable houses.
    # Do not double the whole batch during an outage.
    h = one(h, '  await Promise.all(candidates.map(async h=>{',
            '  const missed=[];\n  async function checkHouse(h, retry=false){')
    h = one(h, "catch{r={status:'unknown',reason:'Календарь временно не ответил.",
            "catch{if(!retry) {missed.push(h);return;} r={status:'unknown',reason:'Календарь временно не ответил.")
    h = one(h, '  }));\n  if(token!==requestVersion)return;results=next;', '''  }
  await Promise.all(candidates.map(h=>checkHouse(h)));
  if (token!==requestVersion) return;
  if (missed.length && (done || candidates.length===1)) {
   section.querySelector('.bpc-count').textContent='Повторно проверяем оставшиеся дома…';
   await Promise.all(missed.map(h=>checkHouse(h,true)));
  } else {
   for (const h of missed) next.set(h.id,{status:'unknown'});
  }
  if(token!==requestVersion)return;results=next;''')
    return one(h, '</head>', """<style>
#bb-stay[data-date-search] [data-share-trip]{gap:7px;line-height:1.28;text-align:center;border-color:#ffc58f80;color:#ffdab1}
#bb-stay [data-share-trip] svg{flex:none}
#bb-stay .bpds-copy-fallback{display:block;color:#eee5d5;font:inherit;font-size:14px;margin:0 0 18px}
#bb-stay .bpds-copy-fallback input{display:block;width:100%;margin-top:7px;border-radius:8px;padding:12px;background:#233b32;color:#fff8eb;border:1px solid #ffdab1;font:inherit;font-size:16px;box-sizing:border-box}
@media(max-width:600px){
 #bb-stay[data-date-search] .bpds-results-head:has([data-share-trip]:not([hidden])){flex-wrap:wrap}
 #bb-stay[data-date-search] .bpds-result-actions:has([data-share-trip]:not([hidden])){width:100%;align-items:stretch}
 #bb-stay[data-date-search] .bpds-result-actions [data-share-trip]{font-size:14px!important;text-align:center}
}
</style></head>""")


def bp_dates(h):
    # Both catalogue links and direct house links stay in the demo picker.
    catalogue = "new URL('./?view=houses#bb-stay',location.href).href"
    h = one(h, "const catalogueHref='/houses';", f"const catalogueHref={catalogue};")
    h = one(h, "catalog:'/houses',winter:", f"catalog:{catalogue},winter:")
    h = one(h, """ /* BP DEFAULT HOUSES 20261120 */
 let mode='houses',validationAttempted=false;""", """ const browseAll=initialURL.searchParams.get('view')==='houses'||initialURL.hash==='#houses';
 let mode=activeHouse||browseAll?'houses':'dates',validationAttempted=false;
 if (browseAll) limit=houses.length;""")
    h = one(h, "Boolean(returning || activeHouse || sharedTrip)", "Boolean(returning || activeHouse || sharedTrip || browseAll)")
    h = one(h, "if (!hasLinkedSelection) restoreTrip();", """if (!hasLinkedSelection && restoreTrip() && initialURL.hash==='#bb-stay') {
  mode='dates'; activeHouse='';
 }""")
    h = one(h, "'house','onlyrooms','dfrom','dto'", "'house','onlyrooms','dfrom','dto','view'")
    h = one(h, " const catalogueHref=", (TOOLS / 'bp-catalogue.js').read_text() + " const catalogueHref=")
    h = one(h, "  showShare=mountShare();", "  showCatalogue=mountCatalogue();\n  showShare=mountShare();")
    h = one(h, "  showShare(dated", """  showCatalogue(dated && !results && !searching ? all : null);
  showShare(dated""")
    h = one(h, "function setMode(next){\n  mode=next;activeHouse='';",
            "function setMode(next,house=''){\n  mode=next;activeHouse=house;")
    h = one(h, "if(close)close.click();const go=()=>section.scrollIntoView(",
            "if(close)close.click();if(mode!=='dates')setMode('dates');const go=()=>section.scrollIntoView(")
    h = one(h, "Сначала выбрать дом</button>", "По дому</button>")
    # Tilda's initial animation is calculated before the offers above the
    # picker are moved. Resolve the incoming fragment once after reordering.
    h = one(h, "if(hash!=='#gift')t_onFuncLoad('t270_scroll',",
            "if(!['#gift','#bb-stay','#houses'].includes(hash))t_onFuncLoad('t270_scroll',")
    h = one(h, "document.documentElement.classList.add('aud-on');",
            """document.documentElement.classList.add('aud-on');
    if (performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') {
      requestAnimationFrame(() => {
        if (['#bb-stay','#houses'].includes(location.hash)) {
          document.getElementById('bb-stay')?.scrollIntoView({block:'start',behavior:'instant'});
        }
      });
    }""")
    h = one(h, "  section.dataset.searchMode=mode;", """  section.querySelector('.bpc-section-heading h2').textContent=dated?'Свободные даты и цены':'Каталог домов';
  section.dataset.searchMode=mode;""")
    h = one(h, "dated?'Когда и с кем хотите отдохнуть?'", "dated?'Даты и гости'")
    h = one(h, "${all.length} из ${houses.length} домов подходят по гостям и удобствам",
            "Подходящих домов: ${all.length} из ${houses.length}")
    h = one(h, ":'Выберите дом';", ":(activeHouse?'Выбранный дом':'Выберите дом');")
    h = one(h, "  showCatalogue(dated", """  section.querySelector('.bpc-count').hidden=!!activeHouse;
  showCatalogue(dated""")
    return one(h, "</head>", "<style>" + (TOOLS / 'bp-catalogue.css').read_text() + "</style></head>")


def mirror(site, route):
    original = HOSTS[site]
    h = source(site, route)
    if site == "br":
        h = one(h, "//" + ASSETS.split("//")[1] + "w.js", "../br.js?v=gift17")
        if not route:
            h = one(h, '<h3 class="brh-card__name">Хаус-4</h3>',
                    '<h3 class="brh-card__name">Хаус-4 Тиффани '
                    '<small style="display:block;font-size:.72em;font-weight:500">(цвет 2027 года)</small></h3>')
            # Keep the live holiday reveal intact. The certificate is a separate sibling.
            marker = '<section class="brh brh-section brh-section--offers"'
            h = one(h, marker, banner(site) + marker)
            # The live page also retries positioning cards after the first layout pass.
            h = one(h, "if (cards.nextElementSibling !== houses) houses.before(offers, cards);",
                    "if (houses.nextElementSibling !== offers || offers.nextElementSibling !== cards) houses.after(offers, cards);")
            h = one(h, "[offers, cards, houseBlock, scenarios(), ny, activities]",
                    "[$('#gift'), houseBlock, offers, cards, scenarios(), ny, activities]")
            h = one(h, "// owner 08.12: houses, then scenarios, New Year under them",
                    "// BR demo: certificate, houses, offers, scenarios, holiday reveal")
        else:
            h = one(h, 'href="' + BR_URL + '" target="_blank" rel="noopener">Выбрать сертификат',
                    'href="./order/">Оформить сертификат')
            h = one(h, 'Выберите номинал, оформление под повод и укажите имя получателя.',
                    'Подарите отдых на Новый год. <strong>Сертификат на&nbsp;20&nbsp;000&nbsp;₽ за&nbsp;17&nbsp;000&nbsp;₽.</strong> Выберите оформление и добавьте поздравление.')
            h = one(h, 'aria-hidden="true">Сертификат на отдых', 'aria-hidden="true">−15%')
    else:
        h = h.replace(ASSETS + WINTER, "../bp.js?v=gift17").replace(BP_URL, ORDER)
        h = h.replace('Его можно использовать через пять дней после покупки.',
                      'Сертификат по новогодней акции активируется через 7 календарных дней после покупки.')
        h = one(h, 'href="#certificate"', 'href="./order/"')
        h = one(h, '>Подарочные сертификаты</span>', '>Сертификаты</span>')
        if not route:
            h = bp_holidays(h)
            # Skip the initial T270 animation to the old position of this anchor.
            h = one(h, "var hash=window.location.hash;t_onFuncLoad('t270_scroll',",
                       "var hash=window.location.hash;if(hash!=='#gift')t_onFuncLoad('t270_scroll',")
            # Keep the panel outside the record cloned for the separate holiday offer.
            h = one(h, '<div id="rec4596018801"', banner(site) + '<div id="rec4596018801"')
            h = one(h, "if (offersRec) heroRec.after(offersRec);",
                    """if (offersRec) {
      const gift = document.getElementById('gift');
      heroRec.after(gift, offersRec);
      // The browser may have resolved the fragment before the block moved.
      if (location.hash === '#gift' && performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') {
        requestAnimationFrame(() => {
          if (location.hash === '#gift') gift.scrollIntoView({block: 'start', behavior: 'instant'});
        });
      }
    }""")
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
<link rel="stylesheet" href="../gift.css?v=gift17">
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
    if site == "bp" and not route:
        h = bp_dates(bp_share(h))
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
    html = one(html, '</head>', '<link rel="stylesheet" href="../../order.css?v=gift17">\n</head>')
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
    html = one(html, 'name="amount" value="10000" checked', 'name="amount" value="10000"')
    html = one(html, 'name="amount" value="20000"', 'name="amount" value="20000" checked')
    html = one(html, 'id="preview-amount">10 000 ₽', 'id="preview-amount">20 000 ₽')
    html = re.sub(r'src="order.js[^"]*"', 'src="order.js?v=gift17"', html)
    if site == "br":
        html = one(html, 'Сертификат на проживание действует 6 месяцев.', 'Новогоднее предложение для номинала 20 000 ₽.')
        html = one(html, '<p class="preview-kind">На проживание</p>', '<p class="preview-kind" id="gc-kind">На отдых</p>')
        html = one(html, '<p class="preview-terms">Срок действия — 6 месяцев.</p>', '<p class="preview-terms" id="gc-activation">Активация через 7 календарных дней после покупки.</p>')
        html = one(html, 'Получатель сможет использовать сертификат на проживание в «Берёзовой роще».',
                   'По новогоднему сертификату можно оплатить проживание и дополнительные услуги.')
        html = one(html, '<p>На проживание в «Берёзовой роще».</p>', '<p>На проживание в «Берёзовой роще». Новогодним сертификатом можно оплатить и дополнительные услуги.</p>')
        html = one(html, 'Срок действия — 6 месяцев. Даты и условия бронирования можно уточнить у менеджера.',
                   'Срок действия обычного сертификата составляет 6 месяцев. Срок действия новогоднего сертификата уточните у менеджера.')
    else:
        html = one(html, '<p class="preview-note">Для нового бронирования. Можно использовать через пять дней после покупки.</p>',
                   '<p class="preview-note" id="gc-activation">Активация через 7 календарных дней после покупки.</p>')
    html = html.replace('</fieldset>', '<div class="gc-total" aria-live="polite"></div>' + RULES + '\n        </fieldset>', 1)
    html = re.sub(r'<button ([^>]*id="send-request"[^>]*)>.*?</button>\s*<p class="hint">.*?</p>',
                  r'<div class="gc-total"></div>\n          <button \1>Проверить заявку</button>\n          <p class="hint">Демо. Заявка не отправляется, оплата не списывается.</p>', html)
    html = re.sub(r'\s*<a id="open-chat".*?</a>', '', html)
    js = re.sub(r"const telegram = .*?;\n", "", js)
    js = one(js, 'const selectedPhoto = order.elements.photo.value;', '''const selectedPhoto = order.elements.photo.value;
  const promo = amount === 20000;
  const rules = order.querySelector('.gc-rules');
  rules.hidden = !promo;
  if (!promo) rules.open = false;
  const kind = get('gc-kind');
  if (kind) kind.textContent = promo ? 'На отдых' : 'На проживание';
  get('gc-activation').textContent = promo
    ? 'Активация через 7 календарных дней после покупки.'
    : (kind ? 'Срок действия 6 месяцев.' : 'Для нового бронирования. Можно использовать через пять дней после покупки.');
  for (const el of document.querySelectorAll('.gc-total')) {
    el.classList.toggle('gc-off', !promo);
    el.innerHTML = promo
      ? '<span>К оплате <b>17&nbsp;000&nbsp;₽</b></span><small>Бонус 3&nbsp;000&nbsp;₽</small>'
      : 'Стоимость для этого номинала уточнит менеджер.';
  }''')
    js = one(js, "'Сумма к оплате: уточнить у менеджера.',",
             "amount === 20000 ? 'Сумма к оплате: 17 000 ₽ (бонус 3 000 ₽).' : 'Сумма к оплате: уточнить у менеджера.',")
    js = js.replace("'Заявка на подарочный сертификат", "'[ДЕМО] Заявка на подарочный сертификат")
    js = js[:js.index('  const link = new URL(telegram)')] + """  get('request-fallback').scrollIntoView({block: 'center'});
""" + js[js.index('\n});', js.index('  chat.click();')):]
    assert html.count('class="gc-total"') == 2 and 'Проверить заявку' in html
    assert 'open-chat' not in html and 'telegram' not in js and 'Сумма к оплате: 17 000' in js
    (dest / "index.html").write_text(html)
    (dest / "order.js").write_text(js)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True, parents=True)
    scripts()
    for site in HOSTS:
        order(site)
        for route in ["", "special"]:
            mirror(site, route)
