"""Read-only mirrors of sitemap URLs; source-level removal of retired activities."""
from pathlib import Path
from urllib.parse import urlsplit,urljoin
from html.parser import HTMLParser
import json,re,html,runpy,sys,hashlib,os
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[2];PARTS=Path(__file__).parent
OUT=ROOT/'prevyu/lid/december-offers-20261203';SOURCE=Path(sys.argv[1])
rules=runpy.run_path(str(PARTS/'remove-retired-activities.py'));transform=rules['transform'];Span=rules['Span']
apply_text=runpy.run_path(str(PARTS/'release2-text.py'))['apply_text']
enhance_programs=runpy.run_path(str(PARTS/'programs-hub.py'))['enhance_programs']
enhance_children=runpy.run_path(str(PARTS/'children-page.py'))['enhance_children']
enhance_newyear=runpy.run_path(str(PARTS/'newyear-house-categories.py'))['enhance_newyear']
enhance_house_mobile=runpy.run_path(str(PARTS/'house-mobile-flow.py'))['enhance_house_mobile']
enhance_navigation=runpy.run_path(str(PARTS/'br-navigation-review.py'))['enhance_navigation']
enhance_bp_menu=runpy.run_path(str(PARTS/'bp-menu-copy.py'))['enhance_bp_menu']
site_filter=os.environ.get('DEMO_SITE')
assert site_filter in (None,'br','bp'), 'DEMO_SITE must be br or bp'
rows=json.loads((SOURCE/'crawl.json').read_text());routes={};manifest=[]
known={'https://ecobr.ru/':'br.html','https://ecobr.ru/special':'br-special.html','https://ecobr.ru/doma':'br-catalog.html','https://barskie-polya.ru/':'bp.html','https://barskie-polya.ru/special':'bp-special.html','https://barskie-polya.ru/houses':'bp-catalog.html'}
for row in rows:
 u=urlsplit(row['url']);site='br' if u.hostname=='ecobr.ru' else 'bp';key=u.scheme+'://'+u.netloc+(u.path.rstrip('/') or '/')
 routes[key]=known.get(key,'site/'+site+'/'+(u.path.strip('/').replace('/','--') or 'home')+'.html')
link_routes=dict(routes)
program_stamp=hashlib.sha256(b''.join((OUT/n).read_bytes() for n in ['br-programs-hub.css','br-programs-hub.js'])+(PARTS/'programs-hub.html').read_bytes()+(PARTS/'programs-hub.py').read_bytes()).hexdigest()[:12]
link_routes['https://ecobr.ru/vip-programmy']='site/br/vip-programmy.html?v='+program_stamp
class Attributes(HTMLParser):
 def __init__(self,t,origin):
  super().__init__(convert_charrefs=False);self.t=t;self.origin=origin;self.lines=[0]+[m.end() for m in re.finditer('\n',t)];self.edits=[];self.feed(t)
 def handle_starttag(self,tag,attrs):
  raw=self.get_starttag_text();row,col=self.getpos();start=self.lines[row-1]+col
  def change(m):
   v=html.unescape(m.group(3))
   if v.startswith('//'):v='https:'+v
   elif v.startswith('/'):v=urljoin(self.origin,v)
   return m.group(1)+'='+m.group(2)+html.escape(v,quote=True)+m.group(2)
  new=re.sub(r'\b(href|src|action|poster)\s*=\s*([\'"])(.*?)\2',change,raw,flags=re.I|re.S)
  if raw!=new:self.edits.append((start,start+len(raw),new))
 def output(self):
  t=self.t
  for a,b,v in reversed(self.edits):t=t[:a]+v+t[b:]
  return t
asset='https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/prevyu/lid/december-offers-20261203/'
for row in rows:
 url=row['url'];u=urlsplit(url);key=u.scheme+'://'+u.netloc+(u.path.rstrip('/') or '/');target=routes[key];p=OUT/target
 if key not in known and (not site_filter or site_filter==('br' if u.hostname=='ecobr.ru' else 'bp')):
  t=(SOURCE/'source'/row['file']).read_text();t=transform(t)
  if key in ['https://ecobr.ru/banchan','https://ecobr.ru/vip-programmy']:
   rec='rec1796853291' if u.path=='/banchan' else 'rec1750245051';s=Span(t,lambda tag,a:a.get('id')==rec).result;assert s
   t=t[:s[1]]+(PARTS/'br-samovar-programs.html').read_text()+t[s[1]:]
  if key=='https://ecobr.ru/vip-programmy':t=enhance_programs(t)
  if key=='https://ecobr.ru/deti':t=enhance_children(t)
  if key=='https://ecobr.ru/new-year':t=enhance_newyear(t)
  needle='if(sameOrigin&&window.BPPreviewRoutes&&!u.pathname.startsWith(base))'
  if needle in t:t=t.replace(needle,"if(sameOrigin&&u.pathname.startsWith('/ber-bar-seasonal-engine/'))return u.href;\n  "+needle,1)
  t=t.replace('window.location.hostname','__DecemberSource.hostname').replace('location.hostname','__DecemberSource.hostname')
  t=t.replace('window.location.pathname','__DecemberSource.pathname').replace('location.pathname','__DecemberSource.pathname')
  t=re.sub(r'<script\b[^>]*>.*?</script>',lambda m:'' if any(x in m.group() for x in ['mc.yandex.ru/metrika/tag.js',"s.id='tildastatscript'",'s.id="tildastatscript"']) else m.group(),t,flags=re.S|re.I)
  t=Attributes(t,u.scheme+'://'+u.netloc).output()
  h='<meta name="robots" content="noindex,nofollow,noarchive"><script>window.__DecemberSource=new URL('+json.dumps(url)+');window.DecemberDemoRoutes='+json.dumps(link_routes)+';document.addEventListener("submit",e=>{e.preventDefault();e.stopImmediatePropagation()},true);</script>'
  h+='<script defer src="'+asset+'source-mirror-routes.js?v='+hashlib.sha256((OUT/'source-mirror-routes.js').read_bytes()).hexdigest()[:10]+'"></script>'
  if key in ['https://ecobr.ru/banchan','https://ecobr.ru/vip-programmy']:
   for n in ['br-brand-fonts.css','br-samovar.css','br-samovar-programs.css','br-samovar-programs.js']:
    if n in t:continue
    h+=('<script defer src="'+asset+n+'"></script>') if n.endswith('.js') else '<link rel="stylesheet" href="'+asset+n+'">'
  t=t.replace('<head>', '<head>'+h,1).replace('<title>','<title>Демо — ',1)
  t=enhance_house_mobile(t,url)
  t=apply_text(t)
  if u.hostname=='ecobr.ru':t=enhance_navigation(t)
  if u.hostname=='ecobr.ru':t=__import__('br_map_winter').winter_map(t)
  if u.hostname=='ecobr.ru' and u.path.startswith('/doma/'):t=__import__('br_booking_rooms').house_booking(t,u.path.rstrip('/').split('/')[-1])
  # The production w.js checks the live hostname and keeps the old menu on GitHub Pages.
  if u.hostname=='ecobr.ru':t=re.sub(r'(<script\b[^>]*\bsrc=[\'"]?)(?:https:)?//bars-ytars-sys.github.io/ber-bar-seasonal-engine/w\.js',lambda m:m.group(1)+asset+'br-site-runtime.js?v='+hashlib.sha256((OUT/'br-site-runtime.js').read_bytes()).hexdigest()[:10],t)
  if u.hostname=='barskie-polya.ru':t=enhance_bp_menu(t)
  p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t)
 v=p.read_text();left=len(re.findall('багги|квадро',v,re.I));assert left==0,(url,left)
 manifest.append({'source':url,'demo':target,'page_id':re.search(r'data-tilda-page-id=[\"\'](\d+)',v).group(1),'remaining':left,'sha256':hashlib.sha256(v.encode()).hexdigest()})
(OUT/'source-mirrors.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print('Built',len(manifest),'read-only sitemap routes; source matches',sum(x['remaining'] for x in manifest))
