(() => {
  const anchors=new Set(['offers-december','offer-contest','offer-romantic','offer-hot']);
  const requested=location.hash.slice(1);
  function ready(){
    const section=document.getElementById(anchors.has(requested)?requested:'offers-december');
    if(!section)return;
    if(requested!=='offers-december'&&anchors.has(requested)){
      const details=section.querySelector('details');if(details)details.open=true;
    }
    if(location.hash.startsWith('#!/tab/'))return;
    const tab=document.querySelector('[data-tab-rec-ids*="900412040"] button');
    if(!tab)return;
    let complete=false;
    const observer=new MutationObserver(reveal);
    function reveal(){
      if(complete)return;
      if(tab.getAttribute('aria-selected')!=='true'||!section.getClientRects().length){tab.click();return;}
      complete=true;observer.disconnect();
      if(anchors.has(requested)){
        history.replaceState(null,'','#'+requested);
        const scroll=()=>{if(location.hash==='#'+requested)section.scrollIntoView({block:'start',behavior:'instant'});};
        scroll();document.fonts.ready.then(scroll);window.addEventListener('load',scroll,{once:true});
      }
    }
    observer.observe(document.getElementById('offers-december').parentElement,{attributes:true,attributeFilter:['class','style']});
    observer.observe(tab.closest('.t1281'),{subtree:true,attributes:true,attributeFilter:['class','aria-selected']});
    reveal();setTimeout(()=>observer.disconnect(),15000);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',ready,{once:true});else ready();
})();
