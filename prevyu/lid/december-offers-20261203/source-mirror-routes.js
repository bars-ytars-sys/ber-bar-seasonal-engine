(() => {
 const base=new URL('.',document.currentScript.src),routes=window.DecemberDemoRoutes||{};
 function link(a){
  const raw=a.getAttribute('href');if(!raw||/^(?:#|tel:|mailto:|javascript:|data:)/.test(raw))return;
  let url;try{url=new URL(raw,location.href)}catch{return}
  const key=url.origin+(url.pathname.replace(/\/$/,'')||'/'),path=routes[key];if(!path)return;
  const next=new URL(path,base),stamp=next.searchParams.get('v');next.search=url.search;
  if(stamp)next.searchParams.set('v',stamp);next.hash=url.hash;
  if(a.href!==next.href)a.href=next.href;
 }
 function scan(root){if(root.matches?.('a[href]'))link(root);root.querySelectorAll?.('a[href]').forEach(link)}
 scan(document);
 new MutationObserver(records=>{for(const r of records){if(r.type==='attributes')link(r.target);else for(const n of r.addedNodes)if(n.nodeType===1)scan(n)}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['href']});
})();
