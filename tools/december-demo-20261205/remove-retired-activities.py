"""Remove retired activities from source HTML; preserve unrelated native repairs."""
import re
from html.parser import HTMLParser
class Span(HTMLParser):
 def __init__(self,text,predicate):
  super().__init__(convert_charrefs=False);self.text=text;self.predicate=predicate;self.lines=[0]+[m.end() for m in re.finditer('\n',text)];self.depth=0;self.begin=None;self.result=None;self.feed(text)
 def pos(self):
  row,col=self.getpos();return self.lines[row-1]+col
 def handle_starttag(self,tag,attrs):
  if self.result:return
  if self.begin is None:
   if not self.predicate(tag,dict(attrs)):return
   self.begin=self.pos();self.tag=tag
  if tag==self.tag:self.depth+=1
 def handle_endtag(self,tag):
  if self.begin is None or self.result or tag!=self.tag:return
  self.depth-=1
  if self.depth==0:self.result=(self.begin,self.text.index('>',self.pos())+1)
 def handle_startendtag(self,tag,attrs):pass
def remove(text,predicate):
 while True:
  s=Span(text,predicate).result
  if not s:return text
  text=text[:s[0]]+text[s[1]:]
def transform(t):
 t=re.sub(r'индивидуальный\s+фотодень','Фотосессия от 1 часа',t,flags=re.I)
 t=re.sub(r'\bфотодень\b','Фотосессия от 1 часа',t,flags=re.I)
 photo=Span(t,lambda tag,a:a.get('id')=='rec1764021431').result if 'rec1764021431' in t else None
 if photo:
  a,b=photo;fragment=t[a:b].replace('ИНДИВИДУАЛЬНЫЙ ФОТОДЕНЬ','Фотосессия от 1 часа')
  fragment=re.sub(r'20(?: |&nbsp;|\xa0)000(?: |&nbsp;|\xa0)руб\.', 'Стоимость уточняйте у менеджера',fragment)
  t=t[:a]+fragment+t[b:]
 t=remove(t,lambda tag,a:a.get('id')=='rec1763992611')
 t=remove(t,lambda tag,a:tag=='a' and 'brh-activity' in a.get('class','').split() and '#baggi' in a.get('href',''))
 t=remove(t,lambda tag,a:tag=='button' and a.get('data-s')=='baggi')
 t=remove(t,lambda tag,a:tag=='div' and a.get('data-group-id')=='1782552398332000012')
 t=re.sub(r"\s*\{\s*к:\s*'baggi',.*?\},",'',t,flags=re.S)
 # These shared records also protect booking room IDs, quiz closure and retired links.
 # Remove only the masking function, its calls and the retired program hook.
 t=re.sub(r'\n  function factualCopy\(\) \{.*?\n  \}\n','\n',t,flags=re.S)
 t=t.replace(' factualCopy();','').replace('factualCopy();','').replace(", 'baggi'",'')
 t=re.sub(r'<div class="занятие">(?:(?!<div).)*?<b>Багги и квадроциклы</b>.*?</div>\s*','',t,flags=re.S)
 t=re.sub(r'<li\b[^>]*>Багги или квадроцикл.*?</li>','',t,flags=re.S)
 t=t.replace('—&nbsp;багги и&nbsp;квадроциклы<br />','')
 t=t.replace('Конная прогулка или катание на&nbsp;квадроцикле по&nbsp;лесу','Конная прогулка по&nbsp;лесу')
 t=t.replace('Прогулка на лошадях или квадроцикле','Прогулка на лошадях')
 t=t.replace(', поездки на багги','').replace(', багги','')
 t=t.replace('В доступе - багги, лошади, квадроциклы.','В доступе - лошади.')
 t=t.replace('SPA или багги и квадроцикл.','SPA.')
 return t
