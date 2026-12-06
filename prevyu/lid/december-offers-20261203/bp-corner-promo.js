(() => {
  'use strict';
  const notice = document.getElementById('bp-contest-popup');
  if (!notice?.classList.contains('bp-corner-promo')) return;
  const slides = [...notice.querySelectorAll('[data-corner-slide]')];
  const dots = [...notice.querySelectorAll('[data-corner-index]')];
  const key = 'bp-december-corner-2026-closed';
  let index = 0, closed = false;
  const dock = document.querySelector('#rec2238427471 .t975');
  const chat = document.querySelector('#rec1798395461 .t898__btn');
  const chatToggle = document.getElementById('t898__btn_input_1798395461');
  function restoreChat() {
    chat?.classList.remove('bp-corner-chat-raised');
    chat?.style.removeProperty('--bp-corner-chat-bottom');
  }
  function place() {
    if (dock) {
      const r = dock.getBoundingClientRect();
      const height = getComputedStyle(dock).position === 'fixed' ? Math.max(0,innerHeight-r.top) : 0;
      notice.style.setProperty('--bp-corner-dock',height+'px');
    }
    if (notice.hidden || !chat) { restoreChat(); return; }
    if (matchMedia('(max-width:639px)').matches) {
      chat.style.setProperty('--bp-corner-chat-bottom',(innerHeight-notice.getBoundingClientRect().top+12)+'px');
      chat.classList.add('bp-corner-chat-raised');
    } else {
      restoreChat();
      notice.style.setProperty('--bp-corner-bottom',(innerHeight-chat.getBoundingClientRect().top+12)+'px');
    }
  }
  let frame;
  function schedulePlace() { if (!frame) frame=requestAnimationFrame(() => {frame=0;place();}); }
  place();
  window.addEventListener('resize',schedulePlace,{passive:true});
  window.addEventListener('scroll',schedulePlace,{passive:true});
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
    notice.hidden = true;
    restoreChat();
    closed = true;
    try { sessionStorage.setItem(key,'1'); } catch { /* Optional storage. */ }
  }
  notice.querySelector('[data-corner-close]').addEventListener('click',close);
  notice.querySelector('[data-corner-next]').addEventListener('click',() => show(index+1));
  dots.forEach((dot,n) => dot.addEventListener('click',() => show(n)));
  notice.addEventListener('click',event => { if (event.target.closest('a[href]')) close(); });
  notice.addEventListener('keydown',event => { if(event.key==='Escape'){event.preventDefault();close();} });
  chatToggle?.addEventListener('change',() => { if (chatToggle.checked && !notice.hidden) close(); });
  const readyAt = performance.now() + 3200;
  function openWhenReady() {
    if (closed || document.visibilityState !== 'visible') return;
    if (performance.now() < readyAt) { setTimeout(openWhenReady,readyAt-performance.now()); return; }
    if (chatToggle?.checked || document.querySelector('dialog[open],.t-popup_show') || document.activeElement?.matches('input,textarea,select,[contenteditable=true]')) {
      setTimeout(openWhenReady,1000); return;
    }
    show(0);
    notice.hidden = false;
    place();
  }
  setTimeout(openWhenReady,3200);
  document.addEventListener('visibilitychange',() => { if(document.visibilityState==='visible') openWhenReady(); });
})();
