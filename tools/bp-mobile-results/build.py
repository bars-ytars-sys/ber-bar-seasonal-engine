"""Non-submitting preview based on a snapshot of the BP homepage."""
from pathlib import Path
import re, sys

root = Path(__file__).resolve().parents[2]
out = root / 'prevyu/lid/bp-mobile-results'
out.mkdir(parents=True, exist_ok=True)
h = Path(sys.argv[1]).read_text()
def replace(old, new):
    global h
    assert h.count(old)==1, old
    h=h.replace(old,new)

replace("if(mode==='dates')search();});", """if(mode!=='dates')return;
    if(!hasDates() && matchMedia('(max-width: 760px)').matches){
      showError('');
      openTrip(state.arrival?'departure':'arrival',section.querySelector('[data-search]'));
      return;
    }
    submitSearch();
  });""")
replace(" async function search(){", """ function submitSearch(){
    search();
    if(searching && matchMedia('(max-width: 760px)').matches){
      requestAnimationFrame(()=>section.querySelector('.bpds-results-head').scrollIntoView({
        block:'start', behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'
      }));
    }
 }
 async function search(){""")
# Only the calendar opened by the search button should continue the search.
replace("else if(partyValid())remember();tripDialog.close();", """else if(partyValid())remember();
  const fromSearch=tripReturnFocus===section.querySelector('[data-search]');
  tripDialog.close();
  if(fromSearch && !removing)submitSearch();""")
replace('</head>', '''<style>@media(max-width:760px){
#bb-stay[data-date-search] .bpds-results-head{scroll-margin-top:calc(76px + env(safe-area-inset-top,0px))}
}</style></head>''')

# Disable Tilda lead submission, analytics and frames. Allow the availability reads.
h=re.sub(r'<script\b[^>]*>.*?</script>',lambda m:'' if any(x in m[0] for x in ['mc.yandex.ru/metrika/', 'tildastatscript']) else m[0],h,flags=re.I|re.S)
h=re.sub(r'<noscript>[^<]*<div>[^<]*<img[^>]*mc\.yandex\.ru[^>]*>.*?</noscript>', '', h, flags=re.I|re.S)
h=h.replace('href="/#','href="#').replace('href="/"','href="#top"')
h=re.sub(r'\b(href|src|poster)=(["\'])/(?!/)',r'\1=\2https://barskie-polya.ru/',h)
def home(js):
    return js.replace('window.location.pathname','location.pathname').replace('location.pathname','window.__bpSource.pathname').replace('location.hostname !== \'barskie-polya.ru\'', 'window.__bpSource.hostname !== \'barskie-polya.ru\'')
runtime='demo/assets/bp-winter-runtime-20261120/winter-3323ccb8e60ae370.js'
h=home(h).replace('https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/'+runtime,'./home.js')
(out/'home.js').write_text(home((root/runtime).read_text()))
replace('<title>', '<title>Демо БП · ')
replace('<meta charset="utf-8" />','''<meta charset="utf-8" />
<meta name="robots" content="noindex,nofollow,noarchive">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="form-action 'none'; connect-src https://public-api.reservationsteps.ru/v1/api/closed_dates_with_reasons https://public-api.reservationsteps.ru/v1/api/min_prices; frame-src 'none'; object-src 'none'; img-src 'self' https://*.maps.yandex.net https://yastatic.net/s3/front-maps-static/ data: blob: https://*.tildacdn.com https://*.tildacdn.info https://bars-ytars-sys.github.io https://barskie-polya.ru; script-src 'self' https://api-maps.yandex.ru https://yastatic.net/s3/front-maps-static/ 'unsafe-inline' 'unsafe-eval' https://*.tildacdn.com https://neo.tildaapi.com https://bars-ytars-sys.github.io">
<script>window.__bpSource=new URL("https://barskie-polya.ru/");
document.addEventListener("submit",function(e){e.preventDefault();if(!e.target.matches("#bb-stay .bpds-form"))e.stopImmediatePropagation()},true);
</script>''')
(out/'index.html').write_text(h)
