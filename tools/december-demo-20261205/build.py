"""Rebuild the six December demo pages from fresh public HTML snapshots."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, urlunsplit
import re, json, hashlib, sys, html, os
import runpy
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'prevyu/lid/december-offers-20261203'
PARTS=Path(__file__).parent
remove_retired=runpy.run_path(str(PARTS/'remove-retired-activities.py'))['transform']
apply_text=runpy.run_path(str(PARTS/'release2-text.py'))['apply_text']
enhance_bp_arrows=runpy.run_path(str(PARTS/'bp-story-arrows.py'))['enhance_bp_arrows']
enhance_navigation=runpy.run_path(str(PARTS/'br-navigation-review.py'))['enhance_navigation']
enhance_bp_menu=runpy.run_path(str(PARTS/'bp-menu-copy.py'))['enhance_bp_menu']
program_stamp=hashlib.sha256(b''.join((OUT/n).read_bytes() for n in ['br-programs-hub.css','br-programs-hub.js'])+(PARTS/'programs-hub.html').read_bytes()+(PARTS/'programs-hub.py').read_bytes()).hexdigest()[:12]
BASE=Path(sys.argv[1])
site_filter=os.environ.get('DEMO_SITE')
assert site_filter in (None,'br','bp'), 'DEMO_SITE must be br or bp'
VOID=set('area base br col embed hr img input link meta param source track wbr'.split())
class Span(HTMLParser):
 def __init__(self,text,predicate,start=0):
  super().__init__(convert_charrefs=False);self.text=text;self.lines=[0];self.lines += [m.end() for m in re.finditer('\n',text)];self.predicate=predicate;self.minimum=start;self.stack=[];self.result=None;self.begin=None;self.inner=None;self.feed(text)
 def pos(self):
  row,col=self.getpos();return self.lines[row-1]+col
 def handle_starttag(self,tag,attrs):
  if self.result:return
  p=self.pos()
  if self.begin is None:
   if p<self.minimum or not self.predicate(tag,dict(attrs)):return
   self.begin=p;self.inner=p+len(self.get_starttag_text())
  if tag not in VOID:self.stack.append(tag)
 def handle_startendtag(self,tag,attrs):pass
 def handle_endtag(self,tag):
  if self.begin is None or self.result or tag not in self.stack:return
  while self.stack:
   if self.stack.pop()==tag:break
  if not self.stack:self.result=(self.begin,self.inner,self.pos(),self.text.index('>',self.pos())+1)
def span(t,predicate,start=0):
 p=Span(t,predicate,start);assert p.result,'Missing target';return p.result
def byid(t,id):return span(t,lambda tag,a:a.get('id')==id)
def grid(t,record,cls):return span(t,lambda tag,a:tag=='div' and cls in a.get('class','').split(),byid(t,record)[1])
def replace_inner(t,s,body):return t[:s[1]]+body+t[s[2]:]
class Attributes(HTMLParser):
 def __init__(self,t,origin):
  super().__init__(convert_charrefs=False);self.t=t;self.origin=origin;self.lines=[0]+[m.end() for m in re.finditer('\n',t)];self.edits=[];self.feed(t)
 def handle_starttag(self,tag,attrs):
  raw=self.get_starttag_text();row,col=self.getpos();start=self.lines[row-1]+col
  def change(m):
   value=html.unescape(m.group(3));key=m.group(1).lower()
   if value.startswith('//'):value='https:'+value
   elif value.startswith('/') and not value.startswith('//'):value=urljoin(self.origin,value)
   return m.group(1)+'='+m.group(2)+html.escape(value,quote=True)+m.group(2)
  new=re.sub(r'\b(href|src|action|poster)\s*=\s*([\'"])(.*?)\2',change,raw,flags=re.I|re.S)
  if raw!=new:self.edits.append((start,start+len(raw),new))
 def handle_startendtag(self,tag,attrs):self.handle_starttag(tag,attrs)
 def output(self):
  t=self.t
  for a,b,v in reversed(self.edits):t=t[:a]+v+t[b:]
  return t
revision=hashlib.sha256(b''.join((OUT/n).read_bytes() for n in ['native-offers.css','mirror-routes.js','december-special.js'])+(BASE/'w.js').read_bytes()).hexdigest()[:10]
manifest_path=ROOT/'.codex-work/december-mirror-20261205/sources.json'
manifest=json.loads(manifest_path.read_text()) if site_filter and manifest_path.exists() else {}
for site in ([site_filter] if site_filter else ['br','bp']):
 origin='https://ecobr.ru' if site=='br' else 'https://barskie-polya.ru'
 for page,route in [('', '/'),('-special','/special'),('-catalog','/doma' if site=='br' else '/houses')]:
  name=site+page;t=(BASE/(name+'.html')).read_text();assert 'id="allrecords"' in t
  manifest[name]={'source':origin+route,'sha256':hashlib.sha256(t.encode()).hexdigest()}
  if not page:
   if site=='br':
    # Select the mobile photo in parser-visible markup, before the first paint.
    hero=byid(t,'br-home-start');fragment=t[hero[0]:hero[3]]
    picture=span(fragment,lambda tag,a:tag=='picture' and a.get('data-k')=='house')
    source='<source data-br-portrait media="(max-width:639px)" type="image/webp" srcset="media/br-hero-portrait-20261206.webp">'
    fragment=fragment[:picture[1]]+source+fragment[picture[1]:]
    fragment=fragment.replace('media="(max-width: 960px)"','media="(min-width:640px) and (max-width:960px)"')
    t=t[:hero[0]]+fragment+t[hero[3]:]
    # The old AVIF is still the native tablet image; never preload it on phones.
    t=re.sub(r'<link\b[^>]*hero-panorama-garland-mobile\.avif[^>]*>',lambda m:m.group().replace('(max-width: 960px)','(min-width:640px) and (max-width:960px)'),t)
    offers=grid(t,'rec3546311701','to-grid')
    t=replace_inner(t,offers,(PARTS/'br-home-offers.html').read_text())
    holiday=span(t,lambda tag,a:tag=='section' and 'br-winter-holiday' in a.get('class','').split())
    native_holiday=BeautifulSoup(t[holiday[0]:holiday[3]],'html.parser')
    photo=native_holiday.select_one('img')
    prototype=(PARTS/'br-newyear-gift.html').read_text()
    prototype=prototype.replace('REPLACE_WITH_CURRENT_NG_PHOTO',html.escape(photo['src'],quote=True))
    prototype=re.sub(r'(<img\b[^>]*\balt=")[^"]*',lambda m:m.group(1)+html.escape(photo['alt'],quote=True),prototype,count=1)
    prototype=prototype.replace('href="/new-year"','href="'+html.escape(native_holiday.select_one('a')['href'],quote=True)+'"')
    replacement='<div class="br-gift-slot br-winter-route" id="br-home-newyear">'+prototype+'</div>'
    t=t[:holiday[0]]+replacement+t[holiday[3]:]
    stories=byid(t,'st-row')
    t=t[:stories[2]]+(PARTS/'br-home-gift.html').read_text()+t[stories[2]:]
    t=t.replace("лента.querySelectorAll('.st__c')","лента.querySelectorAll('.st__c[data-s]')",1)
    gift_template='<template id="br-home-gift-template">'+(PARTS/'br-home-gift.html').read_text()+'</template>'
    t=t.replace('</body>',gift_template+'</body>',1)
   else:
    # Keep the entire native production offer row, including warming weekdays.
    t=t.replace('</body>',(PARTS/'bp-corner-promo.html').read_text()+'</body>',1)
  elif page=='-special':
   number='9004120401' if site=='br' else '9004120402';native='4153950101' if site=='br' else '4154603401'
   record=(PARTS/(site+'-seasonal-record.html')).read_text().replace('Поделитесь кадрами своего отдыха и получите классический чан в подарок.','Классический чан за публикацию поста или Reels об отдыхе.')
   if site=='br':
    t=t.replace('data-tab-rec-ids="4153950101"','data-tab-rec-ids="9004120401,4153950101"').replace('value="4153950101"','value="9004120401,4153950101"')
    g=grid(t,'rec4153950101','to-grid');s=BeautifulSoup(t[g[1]:g[2]],'html.parser');t=replace_inner(t,g,str(s.select_one('#uyutnye-budni')))
    a,b,c,d=byid(t,'rec4153950101');native_record=BeautifulSoup(t[a:d],'html.parser')
    for card in native_record.select('article.to-card'):
     if 'Банный отдых с самоваром' in card.get_text():
      card.decompose()
    for container in native_record.select('.to-grid'):
     if not container.select_one('article'):container.decompose()
    t=t[:a]+str(native_record)+t[d:]
   else:
    t=t.replace('1753397881,1753397891,1753397901,4154603401','9004120402,4154603401')
    t=t.replace('1753397911,1753397921,1753397941','1753397901,1753397881,1753397891,1753397911,1753397921,1753397941')
    b=byid(t,'bo-zavtrak');t=t[:b[0]]+t[b[3]:]
   tabid='1758798101' if site=='br' else '1753397871'
   tabspan=byid(t,'rec'+tabid);tabs=BeautifulSoup(t[tabspan[0]:tabspan[3]],'html.parser')
   selected=None
   for item in tabs.select('[data-tab-rec-ids]'):
    active='900412040' in item.get('data-tab-rec-ids','')
    classes=[c for c in item.get('class',[]) if not c.endswith('_active')]
    if active:classes+=['t1281__tab_active','t1281__tab-style2_active'];selected=item.get('data-tab-rec-ids')
    item['class']=classes
    button=item.select_one('button')
    if button:button['aria-selected']='true' if active else 'false';button['tabindex']='0' if active else '-1'
   for option in tabs.select('option'):
    option.attrs.pop('selected',None)
    if option.get('value')==selected:option['selected']=''
   t=t[:tabspan[0]]+str(tabs)+t[tabspan[3]:]
   at=byid(t,'rec'+native)[0];t=t[:at]+record+t[at:]
  if page=='-catalog' and site=='br':
   needle='const houses = [...D.houses].sort'
   assert needle in t
   t=t.replace(needle, "const romanticOnly = new URLSearchParams(location.search).get('offer') === 'romantic'; const houses = D.houses.filter(h => !romanticOnly || /^(?:baus-[123]|aframe-)/.test(h.id)).sort",1)
  # Preserve production DOM and assets; change only read-only origin guards for the mirror.
  if site=='br':t=t.replace('ИНДИВИДУАЛЬНЫЙ ФОТОДЕНЬ','ФОТОСЕССИЯ ОТ 1 ЧАСА')
  if site=='bp':t=t.replace(' (в Шале без животных)','')
  if site=='bp' and page in ('','-special') and (not page or re.search(r'\bid\s*=\s*[\"\']tulupy[\"\']',t)):
   card=byid(t,'tulupy');fragment=t[card[0]:card[3]]
   needle=' и самовар.</p>'
   assert fragment.count(needle)==1,'Unexpected Barskie Zabavy description'
   fragment=fragment.replace(needle,' и самовар. Также есть ватрушки и лыжи.</p>',1)
   t=t[:card[0]]+fragment+t[card[3]:]
  if site=='bp' and not page:
   # The live runtime matches relative hrefs. Preserve its final house destinations
   # before the mirror makes those anchors absolute.
   map_span=byid(t,'rec1649328981');map_html=t[map_span[1]:map_span[2]]
   map_routes={**{f'/barnhauses/#barn-{n}':f'/barnhauses/barnhause{n}' for n in [1,2]},**{f'/gardens/#garden-{n}':f'/gardens/garden{n}' for n in range(1,6)}}
   for old,new in map_routes.items():
    needle=f'href="{old}"';assert map_html.count(needle)==1,needle
    map_html=map_html.replace(needle,f'href="{new}"')
   t=replace_inner(t,map_span,map_html)
  if site=='bp':
   # The native navigation's preview fallback must not turn a GitHub certificate
   # URL into a path on barskie-polya.ru. Keep the production destination.
   needle="if(sameOrigin&&window.BPPreviewRoutes&&!u.pathname.startsWith(base))"
   if needle in t:t=t.replace(needle,"if(sameOrigin&&u.pathname.startsWith('/ber-bar-seasonal-engine/'))return u.href;\n  "+needle,1)
  t=t.replace('window.location.hostname','__DecemberSource.hostname').replace('location.hostname','__DecemberSource.hostname')
  t=t.replace('window.location.pathname','__DecemberSource.pathname').replace('location.pathname','__DecemberSource.pathname')
  # Remove analytics initializers from the noindex demo, preserving all content and controls.
  t=re.sub(r'<script\b[^>]*>.*?</script>',lambda m:'' if any(x in m.group() for x in ['mc.yandex.ru/metrika/tag.js','s.id=\'tildastatscript\'','s.id="tildastatscript"']) else m.group(),t,flags=re.S|re.I)
  t=Attributes(t,origin).output()
  if site=='br':t=re.sub(r'(<script\b[^>]*\bsrc=[\'"]?)(?:https:)?//bars-ytars-sys.github.io/ber-bar-seasonal-engine/w\.js',r'\1br-site-runtime.js',t)
  title=f'<meta name="robots" content="noindex,nofollow,noarchive"><script>window.__DecemberSource=new URL({json.dumps(origin+route)});window.DecemberDemoSite={json.dumps(site)};window.BPPreviewRoutes={{home:"bp.html",catalog:"bp-catalog.html",winter:"https://barskie-polya.ru/new-year"}};document.addEventListener("submit",e=>{{e.preventDefault();e.stopImmediatePropagation()}},true);</script><link rel="stylesheet" href="native-offers.css?v=20261205"><script defer src="mirror-routes.js?v=20261205"></script>'
  source_manifest=OUT/'source-mirrors.json'
  if source_manifest.exists():
   routes={r['source'].rstrip('/') or r['source']:r['demo'] for r in json.loads(source_manifest.read_text())}
   for home in ['https://ecobr.ru','https://barskie-polya.ru']:
    if home in routes:routes[home+'/']=routes.pop(home)
   routes['https://ecobr.ru/vip-programmy']='site/br/vip-programmy.html?v='+program_stamp
   title+='<script>window.DecemberDemoRoutes='+json.dumps(routes)+';</script><script defer src="source-mirror-routes.js?v='+hashlib.sha256((OUT/'source-mirror-routes.js').read_bytes()).hexdigest()[:10]+'"></script>'
  if not page and site=='br':
   title+='<link rel="preload" as="image" type="image/webp" media="(max-width:639px)" href="media/br-hero-portrait-20261206.webp" fetchpriority="high">'
   title+='<style id="br-hero-first-paint">'+(OUT/'br-hero-first-paint.css').read_text()+'</style>'
   title+='<script>'+(OUT/'br-hero-first-paint.js').read_text()+'</script>'
   for filename in ['december-popup.css','br-home-placement.css','br-home-gift.js','br-as-review.css','br-as-review.js','br-newyear-gift.css','br-newyear-gift.js','br-home-house-photo.js']:
    token=hashlib.sha256((OUT/filename).read_bytes()).hexdigest()[:10]
    url=f'{filename}?v={token}'
    title+=f'<script defer src="{url}"></script>' if filename.endswith('.js') else f'<link rel="stylesheet" href="{url}">'
   title+='<style id="br-gift-integration">'+(OUT/'br-newyear-gift-access.css').read_text()+'</style>'
   title+='<script>document.addEventListener("DOMContentLoaded",()=>{'+(OUT/'br-newyear-gift-access.js').read_text()+'});</script>'
  if not page and site=='bp':
   for filename in ['december-popup.css','bp-corner-promo.css','bp-corner-promo.js','bp-home-placement.css']:
    token=hashlib.sha256((OUT/filename).read_bytes()).hexdigest()[:10]
    url=f'{filename}?v={token}'
    title+=f'<script defer src="{url}"></script>' if filename.endswith('.js') else f'<link rel="stylesheet" href="{url}">'
  if site=='br':title+='<link rel="stylesheet" href="br-brand-fonts.css?v='+hashlib.sha256((OUT/'br-brand-fonts.css').read_bytes()).hexdigest()[:10]+'">'
  if site=='br' and page in ('','-catalog'):
   title+='<style id="br-mobile-house-photos">'+(OUT/'br-mobile-house-photos.css').read_text()+'</style>'
  if page=='-special':title+='<link rel="stylesheet" href="offers.css"><link rel="stylesheet" href="december-popup.css?v=20261205"><script defer src="december-special.js"></script>'
  if page=='-special' and site=='br':title+='<link rel="stylesheet" href="br-samovar.css?v='+hashlib.sha256((OUT/'br-samovar.css').read_bytes()).hexdigest()[:10]+'">'
  if page=='-catalog':title+='<link rel="stylesheet" href="december-popup.css?v=20261205"><script defer src="romantic-catalog.js"></script>'
  t=re.sub(r'(<head\b[^>]*>)',lambda m:m.group()+title,t,count=1,flags=re.I)
  t=t.replace('v=20261205','v='+revision).replace('src=br-site-runtime.js','src=br-site-runtime.js?v='+revision).replace('src="december-special.js"','src="december-special.js?v='+revision+'"')
  t=t.replace('<title>','<title>Демо — ',1)
  t=remove_retired(t)
  if site=='bp' and not page:t=enhance_bp_arrows(t)
  t=apply_text(t)
  if site=='br':t=enhance_navigation(t)
  if site=='br':t=__import__('br_map_winter').winter_map(t)
  if site=='bp':t=enhance_bp_menu(t)
  (OUT/(name+'.html')).write_text(t)
  manifest[name]['demo_sha256']=hashlib.sha256(t.encode()).hexdigest()
w=(BASE/'w.js').read_text().replace('location.hostname','__DecemberSource.hostname').replace('location.pathname','__DecemberSource.pathname')
w=w.replace('<a class="br-mobile-menu__catalog" href="/doma">','<a class="br-mobile-menu__catalog" href="https://ecobr.ru/doma">')
w=w.replace('    element.href = href;\n    element.textContent = text;',"    element.href = href.startsWith('/') ? 'https://ecobr.ru' + href : href;\n    element.textContent = text;")
w=w.replace('a[href*="/doma/"]\');\n    const houses = new Map([...houseLinks].map(a => [new URL(a.href).pathname.replace(/^\\/doma\\/|\\/$/g, \'\'), a]));','a[href*="/doma/"], #rec1728108931 a[href*="doma--"]\');\n    const houses = new Map([...houseLinks].map(a => [new URL(a.href).pathname.replace(/^.*\\/doma\\/|^.*\\/doma--|\\.html$|\\/$/g, \'\'), a]));')
assert 'a[href*="/doma/"], #rec1728108931 a[href*="doma--"]\');\n    const houses = new Map([...houseLinks].map(a => [new URL(a.href).pathname.replace(/^.*\\/doma\\/|^.*\\/doma--|\\.html$|\\/$/g, \'\'), a]));' in w
if site_filter!='bp':(OUT/'br-site-runtime.js').write_text(w)
(ROOT/'.codex-work/december-mirror-20261205').mkdir(parents=True,exist_ok=True)
(ROOT/'.codex-work/december-mirror-20261205/sources.json').write_text(json.dumps(manifest,indent=2))
print('Built demos for '+(site_filter or 'br,bp')+' from source snapshots; other sites untouched.')
