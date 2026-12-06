(() => {
  'use strict';
  const notice = document.getElementById('bp-contest-popup');
  if (!notice?.classList.contains('bp-corner-promo')) return;
  const slides = [...notice.querySelectorAll('[data-corner-slide]')];
  const dots = [...notice.querySelectorAll('[data-corner-index]')];
  const key = 'bp-december-corner-2026-closed';
  let index = 0, closed = false;
  const dock = document.querySelector('#rec2238427471 .t975');
  function placeAboveDock() {
    if (!dock) return;
    const r = dock.getBoundingClientRect();
    const height = getComputedStyle(dock).position === 'fixed' ? Math.max(0,innerHeight-r.top) : 0;
    notice.style.setProperty('--bp-corner-dock',height+'px');
  }
  placeAboveDock();
  window.addEventListener('resize',placeAboveDock,{passive:true});
  if (dock && typeof ResizeObserver === 'function') new ResizeObserver(placeAboveDock).observe(dock);
  try { closed = sessionStorage.getItem(key) === '1'; } catch { /* Optional storage. */ }
  function show(next) {
    index = (next + slides.length) % slides.length;
    slides.forEach((slide,n) => { slide.hidden = n !== index; });
    dots.forEach((dot,n) => dot.setAttribute('aria-current',String(n === index)));
    slides[index].querySelector('img').loading = 'eager';
    notice.querySelector('.bp-corner-deck').scrollTop = 0;
  }
  function close() {
    notice.hidden = true;
    closed = true;
    try { sessionStorage.setItem(key,'1'); } catch { /* Optional storage. */ }
  }
  notice.querySelector('[data-corner-close]').addEventListener('click',close);
  notice.querySelector('[data-corner-next]').addEventListener('click',() => show(index+1));
  dots.forEach((dot,n) => dot.addEventListener('click',() => show(n)));
  notice.addEventListener('click',event => { if (event.target.closest('a[href]')) close(); });
  notice.addEventListener('keydown',event => { if(event.key==='Escape'){event.preventDefault();close();} });
  const readyAt = performance.now() + 3200;
  function openWhenReady() {
    if (closed || document.visibilityState !== 'visible') return;
    if (performance.now() < readyAt) { setTimeout(openWhenReady,readyAt-performance.now()); return; }
    if (document.querySelector('dialog[open],.t-popup_show') || document.activeElement?.matches('input,textarea,select,[contenteditable=true]')) {
      setTimeout(openWhenReady,1000); return;
    }
    show(0);
    placeAboveDock();
    notice.hidden = false;
  }
  setTimeout(openWhenReady,3200);
  document.addEventListener('visibilitychange',() => { if(document.visibilityState==='visible') openWhenReady(); });
})();
