(() => {
  'use strict';
  const notice = document.getElementById('bp-contest-popup');
  if (!notice?.classList.contains('bp-corner-promo')) return;
  const slides = [...notice.querySelectorAll('[data-corner-slide]')];
  const dots = [...notice.querySelectorAll('[data-corner-index]')];
  const key = 'bp-december-corner-2026-closed';
  let index = 0, closed = false;
  const reducedMotion = matchMedia('(prefers-reduced-motion:reduce)');
  let autoTimer, autoStopped = reducedMotion.matches, swipe, ignoreClickUntil = 0;
  function stopAutoplay() {
    autoStopped = true;
    clearInterval(autoTimer);
    autoTimer = undefined;
  }
  reducedMotion.addEventListener('change',() => {if(reducedMotion.matches)stopAutoplay();});
  const dock = document.querySelector('#rec2238427471 .t975');
  const chatToggle = document.getElementById('t898__btn_input_1798395461');
  function restoreChat() {
    document.documentElement.classList.remove('bp-corner-open');
  }
  function hasOpenPopup() {
    return !!document.querySelector('.t-popup_show,dialog[open],.nolimPopUp') || window.nlm082open === true || window.nlm020obj?.isOpen === true;
  }
  function place() {
    const suppressed = hasOpenPopup();
    if(notice.classList.contains('bp-corner-suppressed')!==suppressed)notice.classList.toggle('bp-corner-suppressed',suppressed);
    document.documentElement.classList.toggle('bp-corner-open',!notice.hidden&&!suppressed);
    if (dock) {
      const r = dock.getBoundingClientRect();
      const height = getComputedStyle(dock).position === 'fixed' ? Math.max(0,innerHeight-r.top) : 0;
      notice.style.setProperty('--bp-corner-dock',height+'px');
    }
  }
  let frame;
  function schedulePlace() { if (!frame) frame=requestAnimationFrame(() => {frame=0;place();}); }
  place();
  window.addEventListener('resize',schedulePlace,{passive:true});
  window.addEventListener('scroll',schedulePlace,{passive:true});
  new MutationObserver(records => {
    if(records.some(record => record.target!==notice&&!notice.contains(record.target)))schedulePlace();
  }).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['class','open','style']});
  if (dock && typeof ResizeObserver === 'function') new ResizeObserver(schedulePlace).observe(dock);
  try { closed = sessionStorage.getItem(key) === '1'; } catch { /* Optional storage. */ }
  function show(next) {
    index = (next + slides.length) % slides.length;
    slides.forEach((slide,n) => { slide.hidden = n !== index; });
    dots.forEach((dot,n) => dot.setAttribute('aria-current',String(n === index)));
    slides[index].querySelector('img').loading = 'eager';
    notice.querySelector('.bp-corner-deck').scrollTop = 0;
  }
  function close() {
    stopAutoplay();
    notice.hidden = true;
    restoreChat();
    closed = true;
    try { sessionStorage.setItem(key,'1'); } catch { /* Optional storage. */ }
  }
  notice.querySelector('[data-corner-close]').addEventListener('click',close);
  notice.querySelector('[data-corner-next]').addEventListener('click',() => show(index+1));
  dots.forEach((dot,n) => dot.addEventListener('click',() => show(n)));
  notice.addEventListener('click',event => {
    stopAutoplay();
    if(performance.now()<ignoreClickUntil){event.preventDefault();event.stopImmediatePropagation();}
  },true);
  function endSwipe(x,y) {
    if(!swipe)return;
    const dx=x-swipe.x,dy=y-swipe.y;
    swipe=undefined;
    if(Math.abs(dx)>=40&&Math.abs(dx)>Math.abs(dy)*1.2){show(index+(dx<0?1:-1));ignoreClickUntil=performance.now()+400;}
  }
  notice.addEventListener('pointerdown',event => {
    stopAutoplay();
    ignoreClickUntil = 0;
    if(event.pointerType==='touch'||event.pointerType==='pen')swipe={x:event.clientX,y:event.clientY,id:event.pointerId};
  },{passive:true});
  document.addEventListener('pointerup',event => {if(swipe?.id===event.pointerId)endSwipe(event.clientX,event.clientY);},{passive:true});
  document.addEventListener('pointercancel',() => {swipe=undefined;},{passive:true});
  notice.addEventListener('touchstart',event => {
    stopAutoplay();
    ignoreClickUntil = 0;
    if(!window.PointerEvent&&event.touches.length===1)swipe={x:event.touches[0].clientX,y:event.touches[0].clientY};
  },{passive:true});
  if(!window.PointerEvent)document.addEventListener('touchend',event => {const touch=event.changedTouches[0];if(touch)endSwipe(touch.clientX,touch.clientY);},{passive:true});
  notice.addEventListener('click',event => { if (event.target.closest('a[href]')) close(); });
  notice.addEventListener('keydown',event => { if(event.key==='Escape'){event.preventDefault();close();} });
  chatToggle?.addEventListener('change',() => { if (chatToggle.checked && !notice.hidden) close(); });
  const readyAt = performance.now() + 3200;
  function openWhenReady() {
    if (closed || !notice.hidden || document.visibilityState !== 'visible') return;
    if (performance.now() < readyAt) { setTimeout(openWhenReady,readyAt-performance.now()); return; }
    if (chatToggle?.checked || hasOpenPopup() || document.activeElement?.matches('input,textarea,select,[contenteditable=true]')) {
      setTimeout(openWhenReady,1000); return;
    }
    show(0);
    notice.hidden = false;
    place();
    if(!autoStopped)autoTimer=setInterval(() => {if(!notice.hidden&&!notice.classList.contains('bp-corner-suppressed')&&document.visibilityState==='visible')show(index+1);},6000);
  }
  setTimeout(openWhenReady,3200);
  document.addEventListener('visibilitychange',() => { if(document.visibilityState==='visible') openWhenReady(); });
})();
