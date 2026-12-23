"""Build the isolated BP preview with build.py homepage.html booking.html."""
from pathlib import Path
import re, sys, hashlib

base = Path(__file__).resolve().parent
repo = base.parents[1]
out = repo / 'prevyu/lid/bp-picker-20261223'
out.mkdir(parents=True, exist_ok=True)
page = Path(sys.argv[1]).read_bytes()
print('Homepage',hashlib.sha256(page).hexdigest())
h = page.decode()

def one(src, a, b):
    if src.count(a) != 1:
        raise ValueError(f'Check source [{src.count(a)}] {a[:80]}')
    return src.replace(a,b)

# Keep the snapshot and its copy of the winter script separate from the live runtime.
runtime = 'demo/assets/bp-winter-runtime-20261120/winter-3323ccb8e60ae370.js'
js = (repo/runtime).read_text().replace('location.pathname','window.__bpSource.pathname').replace('location.hostname','window.__bpSource.hostname')
# Reuse the validated mobile flow on wide screens as well. A manual search
# scrolls, party changes, direct links and initial renders never move the page.
js = one(js, "const mobile = matchMedia('(max-width: 760px)');\n  const isDateForm = form => mobile.matches &&", "const isDateForm = form =>")
js = one(js, """  function bind() {
    const method = mobile.matches ? 'addEventListener' : 'removeEventListener';
    section[method]('submit', pickMissingDates, true);
    section[method]('submit', showResults);
  }
  bind();
  mobile.addEventListener('change', bind);""","""  section.addEventListener('submit', pickMissingDates, true);
  section.addEventListener('submit', showResults);""")
js = one(js,"head.style.scrollMarginTop = 'calc(76px + env(safe-area-inset-top, 0px))';", """const header = document.querySelector('#rec1185050691 .t396__artboard');
      const bottom = header?.getBoundingClientRect().bottom || 0;
      head.style.scrollMarginTop = Math.max(76, Math.min(180, Math.ceil(bottom) + 18)) + 'px';""")
js = js.replace('// BP homepage: mobile','// BP demo: mobile and desktop')
(out/'winter.js').write_text(js)
h = h.replace('https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/'+runtime, './winter.js')
assert './winter.js' in h
# Only the native top-right link and its mobile copy bypass the in-page planner.
# A nonempty query keeps the existing Tilda anchor rewriter from intercepting it.
key = ' data-tilda-event-name="/tilda/click/rec1185050691/button1752779495403"'
booking = 'https://barskie-polya.ru/booking?scroll_to_rooms=1'
h = one(h,'href="/#bb-stay"'+key,'href="'+booking+'"'+key)
h = one(h, '  const general=section.querySelector(\'.bpds-all-options\');', """  const headerUrl=canCheckout()?checkout():'https://barskie-polya.ru/booking?scroll_to_rooms=1';
  document.querySelectorAll('#rec1185050691 [data-elem-id="1752779495403"] > a, #rec1185050691 .demo-ny-mobile-book').forEach(link=>{
    if(link.href!==headerUrl)link.href=headerUrl;
  });
  const general=section.querySelector('.bpds-all-options');""")
h = one(h, " /* BP DEFAULT HOUSES 20261120 */\n let mode='houses',", """ // The chooser defaults to dates, unless a house was requested.
 let mode=activeHouse||initialURL.hash==='#houses'?'houses':'dates',""")
h = one(h, "if (!hasLinkedSelection) restoreTrip();", "if (!hasLinkedSelection && initialURL.hash!=='#houses') {restoreTrip();mode='dates';activeHouse='';}")
h = one(h,'if(close)close.click();const go=()=>section.scrollIntoView(', "if(close)close.click();if(mode!=='dates')setMode('dates');const go=()=>section.scrollIntoView(")
h = one(h,"catalog:'/houses',winter:'/new-year'","catalog:'https://barskie-polya.ru/houses',winter:'https://barskie-polya.ru/new-year'")
h = one(h,"const catalogueHref='/houses';","const catalogueHref='https://barskie-polya.ru/houses';")
# An inherited page handler cancels native Escape even when the trip dialog is open.
h = one(h, "  tripDialog.addEventListener('keydown',tripKeys);", """  tripDialog.addEventListener('keydown',tripKeys);
  window.addEventListener('keydown',e=>{
   if(e.key!=='Escape'||!tripDialog.open)return;
   e.preventDefault();e.stopImmediatePropagation();tripDialog.close();
  },true);""")
# Put a route out of the planner next to its main action, even before a search.
h = one(h, '<p class="bpds-form-hint">Дом заранее выбирать не нужно. Проверим все подходящие варианты.</p>', '<p class="bpds-form-hint"><a href="${catalogueHref}" class="bpds-open-catalog">Открыть каталог всех 15 домов</a><span hidden></span></p>')
h = one(h,"section.querySelector('.bpds-form-hint').textContent=dated?'Дом заранее выбирать не нужно. Проверим все подходящие варианты.':'Выберите дом ниже и откройте «Даты и цены». Даты можно применить ко всем домам.';", """section.querySelector('.bpds-open-catalog').hidden=!dated;
  const hint=section.querySelector('.bpds-form-hint span');
  hint.hidden=dated;
  hint.textContent='Выберите дом ниже и откройте «Даты и цены». Даты можно применить ко всем домам.';""")
h = one(h, '</head>', """<style>
#bb-stay .bpds-open-catalog:not([hidden]){display:inline-flex;align-items:center;min-height:32px;font-size:14px;color:inherit!important;text-decoration:underline;text-underline-offset:4px}
#bb-stay .bpds-open-catalog:hover{color:#efbc8c!important}
#bb-stay[data-search-mode="dates"] .bpds-form-hint{text-align:center}
</style></head>""")
h = one(h,'<a class="aud-btn aud-btn--main" href="#zayavka">Подобрать дом</a>', '<button class="aud-btn aud-btn--main" type="button" aria-haspopup="dialog" aria-controls="bp-fast" data-bp-fast>Подобрать дом</button>')
# The demo disables analytics. Its header must not inherit the 300 ms statistics
# redirect, or Tilda's 500 ms fade-out redirect. Use ordinary browser navigation.
h = one(h, "class='tn-atom js-click-zero-stat'\nhref=\"" + booking + '\"' + key,
        "class='tn-atom'\nhref=\"" + booking + '\" data-bp-booking')
h = one(h, "var goTo=this.getAttribute('href');if(goTo!==null&&!goTo.startsWith('#'))",
        "var goTo=this.getAttribute('href');if(this.matches('[data-bp-booking], .demo-ny-mobile-book, #bb-stay [data-checkout]'))return;if(goTo!==null&&!goTo.startsWith('#'))")
h = one(h, "</head>", (base/'booking-transition.html.inc').read_text() + "</head>")
# Keep forms and counters offline. The only cross-origin data calls are read-only availability lookups.
h=re.sub(r'<script\b[^>]*>.*?</script>',lambda m:'' if any(x in m[0] for x in ['mc.yandex.ru/metrika/', 'tildastatscript']) else m[0],h,flags=re.I|re.S)
h=re.sub(r'<noscript>[^<]*<div>[^<]*<img[^>]*mc\.yandex\.ru[^>]*>.*?</noscript>', '', h, flags=re.I|re.S)
h=h.replace('href="/#','href="#').replace('href="/"','href="#top"')
h=re.sub(r'\b(href|src|poster)=(["\'])/(?!/)',r'\1=\2https://barskie-polya.ru/',h)
h=h.replace('window.location.pathname', 'location.pathname').replace('location.pathname','window.__bpSource.pathname')
# JS with new URL(...).pathname is unaffected.
guard="""<meta name="robots" content="noindex,nofollow,noarchive">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="form-action 'none'; connect-src 'self' https://widget.reservationsteps.ru https://reservationsteps.ru https://public-api.reservationsteps.ru/v1/api/closed_dates_with_reasons https://public-api.reservationsteps.ru/v1/api/min_prices; frame-src 'none'; object-src 'none'; img-src https://*.maps.yandex.net https://yastatic.net/s3/front-maps-static/ data: blob: https://*.tildacdn.com https://*.tildacdn.info https://bars-ytars-sys.github.io https://barskie-polya.ru; script-src 'self' https://widget.reservationsteps.ru https://api-maps.yandex.ru https://yastatic.net/s3/front-maps-static/ 'unsafe-inline' 'unsafe-eval' https://*.tildacdn.com https://neo.tildaapi.com https://bars-ytars-sys.github.io">
<script>window.__bpSource=new URL("https://barskie-polya.ru/");
document.addEventListener("submit",function(e){e.preventDefault();if(!e.target.matches("#bp-fast-form, #bb-stay .bpds-form"))e.stopImmediatePropagation()},true);
</script>"""
h=h.replace('<meta charset="utf-8" />','<meta charset="utf-8" />'+guard,1).replace('<title>','<title>Демо БП · ',1)
assert "Content-Security-Policy" in h
form=(base.parent/'bp-short-form-20261215/short-form.html.inc').read_text()
form=one(form,'Подберём свободный дом за&nbsp;5&nbsp;минут','Помочь выбрать дом?')
form=one(form,'Пришлём 2–3 варианта с ценами.<br>Отвечаем с 9:00 до 24:00.', 'Оставьте заявку, и мы пришлём варианты с ценами.<br>Отвечаем с 9:00 до 24:00.')
form=one(form,'// Only the opt-in preview counts time. No form values are persisted.', '// Count only visible time. Remember a single prompt per tab, never form values.')
form=one(form,"const timed=new URLSearchParams(location.search).get('form')==='5min';","")
form=one(form,"if(timed&&!direct&&!seen)","if(!direct&&!seen)")
form=one(form,"if(timed){try{sessionStorage.setItem(key,'1')}catch{}}","try{sessionStorage.setItem(key,'1')}catch{}")
form=one(form,"bp-short-form:seen:20261215","bp-picker:seen:20261223")
form=one(form,"if(timed){try{seen=sessionStorage.getItem(key)==='1'}catch{}}", """try{
   seen=sessionStorage.getItem(key)==='1';
   const saved=Number(sessionStorage.getItem(key+':left')??remaining);
   if(Number.isFinite(saved)&&saved>=0&&saved<remaining)remaining=saved;
 }catch{}""")
form=one(form,'if(document.hidden)return;',"""if(document.hidden){
     try{sessionStorage.setItem(key+':left',String(Math.max(0,remaining)))}catch{}
     return;
   }""")
form=one(form,"const focused=document.activeElement?.closest('input,textarea,select,form,[contenteditable=\"true\"],#bb-stay');","const focused=document.activeElement?.closest('input,textarea,select,[contenteditable=\"true\"]');")
form=one(form,"if(busy||focused||selecting||document.fullscreenElement){","if(busy||focused||selecting||document.fullscreenElement||document.querySelector('#bpds-house-results[aria-busy=true]')){")
form=one(form,'   last=trigger;dates();screen(false);dialog.showModal();',"""   last=trigger;
   const stay=document.querySelector('#bb-stay[data-search-mode="dates"]');
   if(stay){
     arrive.value=stay.querySelector('[data-arrival]').value;
     leave.value=stay.querySelector('[data-departure]').value;
     setGuests(Number(stay.querySelector('[data-adults]').value)+Number(stay.querySelector('[data-children]').value));
   }
   dates();screen(false);dialog.showModal();""")
# The demo page starts at the date controls. Do not have the widget scroll
# past them once before and once after its initial availability response.
h=h.replace(booking,'./booking/?scroll_to_rooms=0')
h=h.replace("new URL('https://barskie-polya.ru/booking')","new URL('./booking/',location.href)")
h=one(h,"children:JSON.stringify(state.children),scroll_to_rooms:1","children:JSON.stringify(state.children),scroll_to_rooms:0")
h=one(h,"u.searchParams.set('scroll_to_rooms','1');return u.href;\n }\n function returnUrl", "u.searchParams.set('scroll_to_rooms','0');return u.href;\n }\n function returnUrl")
h=h.replace('Проверить даты и забронировать','Цены на мои даты')
h=one(h,'</body>',form+'\n</body>')
h=re.sub(r'[ \t]+$', '', h, flags=re.MULTILINE)
(out/'index.html').write_text(h)
print(out)
# Keep the real provider widget and options intact. Only the outer demo page
# controls first paint, local navigation and the space reserved while loading.
b=Path(sys.argv[2]).read_text()
assert 'data-tilda-page-id="41939067"' in b
b=re.sub(r'<script\b[^>]*>.*?</script>',lambda m:'' if any(x in m[0] for x in ['mc.yandex.ru/metrika/', 'tildastatscript']) else m[0],b,flags=re.I|re.S)
b=re.sub(r'<noscript>[^<]*<div>[^<]*<img[^>]*mc\.yandex\.ru[^>]*>.*?</noscript>', '', b, flags=re.I|re.S)
b=one(b,'<title>', '<title>Демо БП · ')
b=one(b,'<meta charset="utf-8" />','<meta charset="utf-8" />'+(base/'booking-page.html.inc').read_text())
b=b.replace('window.location.pathname','location.pathname').replace('location.pathname', "'/booking'")
b=b.replace('Проверить даты и забронировать','Цены на мои даты')
b=one(b,'href="/#bb-stay"'+key,'href="#bp-frame-area"'+key)
b=b.replace('href="/booking"','href="#bp-frame-area"')
b=b.replace('href="/#','href="../#').replace('href="/"','href="../"')
b=re.sub(r'\b(href|src|poster)=(["\x27])/(?!/)',r'\1=\2https://barskie-polya.ru/',b)
b=one(b,'<span id="bp-booking-selection">Вы можете вернуться к выбору и продолжить бронирование</span>', '<h1>Онлайн-бронирование</h1><span id="bp-booking-selection">Барские поля</span>')
b=one(b,"const u=new URL('/',base);","const u=new URL('../',base);")
b=one(b,'href="https://barskie-polya.ru/#bb-stay">← К выбору отдыха','href="../#bb-stay">← К выбору отдыха')
b=one(b,'<div id="booking_iframe"',(base/'booking-status.html.inc').read_text()+'<div id="booking_iframe"')
loader='https://widget.reservationsteps.ru/iframe/library/dist/booking_iframe.js'
b=one(b,'<script src="'+loader+'"></script> <script type="text/javascript">','''</section><script async id="bp-booking-library" src="'''+loader+'''"></script><script>
function startBPBooking(){''')
b=one(b,'BnovoBookFrame.init();\n})();','''BnovoBookFrame.init();
})();
}
if(typeof BookingIframe==='function')startBPBooking();
else document.getElementById('bp-booking-library').addEventListener('load',startBPBooking,{once:true});''')
(out/'booking').mkdir(exist_ok=True)
(out/'booking/index.html').write_text(re.sub(r'[ \t]+$', '', b, flags=re.MULTILINE))
