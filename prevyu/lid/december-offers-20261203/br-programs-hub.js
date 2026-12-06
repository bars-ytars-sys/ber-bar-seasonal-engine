/* Stable server-rendered photo cards replace the racing VIP Zero-block. */
(() => {
  const hub = document.getElementById('br-programs-hub');
  if (!hub) return;
  const nav = hub.querySelector('.br-programs-tabs');
  const tabs = [...nav.querySelectorAll('a[href^="#"]')];
  const panels = tabs.map(tab => document.getElementById(tab.hash.slice(1)));
  const aliases = {'#samovar':'#br-programs-bath','#br-samovar-programs':'#br-programs-bath','#br-samovar-offer':'#br-programs-bath','#br-nov-scenarios-title':'#prazdniki'};
  nav.setAttribute('role','tablist');
  tabs.forEach((tab,i) => {
    tab.setAttribute('role','tab');
    tab.setAttribute('aria-controls',panels[i].id);
    panels[i].setAttribute('role','tabpanel');
    panels[i].setAttribute('aria-labelledby',tab.id);
  });
  function show(index, updateHash=false, focus=false) {
    tabs.forEach((tab,i) => {
      const active = i === index;
      tab.setAttribute('aria-selected',String(active));
      tab.removeAttribute('aria-current');
      tab.tabIndex = active ? 0 : -1;
      panels[i].hidden = !active;
    });
    if (updateHash) history.replaceState(null,'',tabs[index].hash);
    if (focus) tabs[index].focus();
  }
  function fromHash() {
    const hash = aliases[location.hash] || location.hash;
    const index = tabs.findIndex(tab => tab.hash === hash);
    if (index >= 0) show(index);
  }
  tabs.forEach((tab,index) => {
    tab.addEventListener('click',event => {
      event.preventDefault();
      show(index,true);
    });
    tab.addEventListener('keydown',event => {
      let next;
      if(event.key === 'ArrowRight') next = (index+1)%tabs.length;
      else if(event.key === 'ArrowLeft') next = (index+tabs.length-1)%tabs.length;
      else if(event.key === 'Home') next = 0;
      else if(event.key === 'End') next = tabs.length-1;
      if(next === undefined) return;
      event.preventDefault();
      show(next,true,true);
    });
  });
  show(0);
  fromHash();
  window.addEventListener('hashchange',fromHash);
})();
