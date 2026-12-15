"""Generate an isolated, non-submitting BP demo from the current public page."""
from pathlib import Path
from urllib.request import urlopen
import re, sys, hashlib
base=Path(__file__).resolve().parent
src=Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else urlopen('https://barskie-polya.ru/', timeout=20).read()
print("BP source",hashlib.sha256(src).hexdigest())
h=src.decode()
cta='<a class="aud-btn aud-btn--main" href="#zayavka">Подобрать дом</a>'
assert h.count(cta)==1 and 'id="bp-audit-js"' in h
h=h.replace(cta,'<button class="aud-btn aud-btn--main" type="button" aria-haspopup="dialog" aria-controls="bp-fast" data-bp-fast>Подобрать дом</button>')
# Copy review on 15 December, scoped to the lead and the breakfast card.
copy_edits = [
    ('У каждого — мангал и банный чан<span class="bp-calm__lead-more">, в отдельных — своя баня и закрытая территория</span>. Будни — от 8&nbsp;000&nbsp;₽ за ночь, <b class="aud-lead-hl">завтраки включены</b>.',
     'У каждого дома есть мангал и банный чан.<span class="bp-calm__lead-more"> В некоторых домах есть своя баня и закрытая территория.</span> В будни проживание стоит от 8&nbsp;000&nbsp;₽ за ночь. <b class="aud-lead-hl">Завтраки включены</b>.'),
    ('Просыпайтесь без спешки, любуйтесь зимним лесом — а завтрак мы доставим прямо в домик!',
     'Просыпайтесь без спешки и любуйтесь зимним лесом. Завтрак мы доставим прямо в домик!'),
    ('для всех гостей — и в будни, и в выходные.',
     'для всех гостей. Предложение действует и в будни, и в выходные.'),
]
for old, new in copy_edits:
    if h.count(old) != 1:
        raise ValueError(f'Check original BP text before rebuilding: {old[:36]}')
    h=h.replace(old,new,1)
# Disable real analytics and all submissions, including legacy Tilda forms.
h=re.sub(r'<script\b[^>]*>.*?</script>',lambda m:'' if any(x in m[0] for x in ['mc.yandex.ru/metrika/', 'tildastatscript']) else m[0],h,flags=re.I|re.S)
h=re.sub(r'<noscript>[^<]*<div>[^<]*<img[^>]*mc\.yandex\.ru[^>]*>.*?</noscript>', '', h, flags=re.I|re.S)
h=h.replace('href="/#','href="#').replace('href="/"','href="#top"')
h=re.sub(r'\b(href|src|poster)=(["\'])/(?!/)',r'\1=\2https://barskie-polya.ru/',h)
h=h.replace('window.location.pathname', 'location.pathname').replace('location.pathname','window.__bpSource.pathname')
# JS with new URL(...).pathname is unaffected.
guard="""<meta name="robots" content="noindex,nofollow,noarchive">
<meta name="referrer" content="no-referrer">
<meta http-equiv="Content-Security-Policy" content="form-action 'none'; connect-src 'none'; frame-src 'none'; object-src 'none'; img-src https://*.maps.yandex.net https://yastatic.net/s3/front-maps-static/ data: blob: https://*.tildacdn.com https://*.tildacdn.info https://bars-ytars-sys.github.io https://barskie-polya.ru; script-src https://api-maps.yandex.ru https://yastatic.net/s3/front-maps-static/ 'unsafe-inline' 'unsafe-eval' https://*.tildacdn.com https://neo.tildaapi.com https://bars-ytars-sys.github.io">
<script>window.__bpSource=new URL("https://barskie-polya.ru/");
document.addEventListener("submit",function(e){e.preventDefault();if(e.target.id!=="bp-fast-form")e.stopImmediatePropagation()},true);
</script>"""
h=h.replace('<meta charset="utf-8" />','<meta charset="utf-8" />'+guard,1).replace('<title>','<title>Демо БП · ',1)
assert h.count('</body>')==1
h=h.replace('</body>',(base/'short-form.html.inc').read_text()+'\n</body>')
out=base.parents[1]/'prevyu/lid/bp-short-form'/'index.html'
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(h)
print(out, len(h))
