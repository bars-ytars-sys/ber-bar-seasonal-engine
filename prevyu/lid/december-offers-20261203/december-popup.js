(() => {
  'use strict';
  const dialog = document.querySelector('.dec-spotlight[data-dec-carousel]');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  const triggers = document.querySelectorAll(`[data-dec-open][aria-controls="${dialog.id}"]`);
  const slides = [...dialog.querySelectorAll('[data-promo-slide]')];
  const dots = [...dialog.querySelectorAll('[data-promo-index]')];
  const deck = dialog.querySelector('.dec-spotlight-deck');
  const sessionKey = `december-2026-contest-${dialog.dataset.brand}`;
  let opener, index = 0, touch, seen = false;
  try { seen = sessionStorage.getItem(sessionKey) === 'seen'; } catch { /* Optional storage. */ }
  const focusables = () => [...dialog.querySelectorAll('button,a[href],summary,[tabindex]:not([tabindex="-1"])')]
    .filter(element => !element.disabled && element.getClientRects().length && getComputedStyle(element).visibility !== 'hidden');
  function show(next) {
    index = (next + slides.length) % slides.length;
    for (const [number, slide] of slides.entries()) {
      slide.hidden = number !== index;
      slide.inert = number !== index;
      slide.setAttribute('aria-hidden', String(number !== index));
      slide.querySelectorAll('details').forEach(details => { details.open = false; });
    }
    dots.forEach((dot, number) => dot.setAttribute('aria-current', String(number === index)));
    dialog.setAttribute('aria-labelledby', slides[index].querySelector('h2').id);
    dialog.querySelector('.home-promo-status').textContent = `Предложение ${index + 1} из ${slides.length}: ${slides[index].querySelector('h2').textContent}`;
    slides[index].querySelector('img').loading = 'eager';
    deck.scrollTop = 0;
    if (document.activeElement?.closest('[data-promo-slide][hidden]')) dots[index].focus({preventScroll:true});
  }

  function open(next = 0, trigger) {
    if (dialog.open || document.querySelector('dialog[open],.t-popup_show')) return;
    opener = trigger || document.activeElement;
    show(next);
    dialog.showModal();
    seen = true;
    try { sessionStorage.setItem(sessionKey, 'seen'); } catch { /* Optional storage. */ }
    dialog.querySelector('[autofocus]').focus({preventScroll:true});
  }
  for (const trigger of triggers) {
    trigger.addEventListener('click', event => { event.preventDefault(); open(Number(trigger.dataset.decSlide || 0), trigger); });
  }
  dialog.querySelector('[data-promo-prev]').addEventListener('click', () => show(index - 1));
  dialog.querySelector('[data-promo-next]').addEventListener('click', () => show(index + 1));
  dots.forEach(dot => dot.addEventListener('click', () => show(Number(dot.dataset.promoIndex))));
  deck.addEventListener('pointerdown', event => {
    if (event.pointerType !== 'touch' || event.target.closest('button,a,summary')) return;
    touch = {x:event.clientX, y:event.clientY};
  }, {passive:true});
  deck.addEventListener('pointercancel', () => { touch = undefined; });
  deck.addEventListener('pointerup', event => {
    if (!touch) return;
    const dx = event.clientX - touch.x, dy = event.clientY - touch.y;
    touch = undefined;
    if (Math.abs(dx) >= 48 && Math.abs(dx) > Math.abs(dy) * 1.3) show(index + (dx < 0 ? 1 : -1));
  }, {passive:true});
  dialog.querySelector('[data-dec-close]').addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => {
    if (opener?.isConnected) opener.focus({preventScroll:true});
  });
  dialog.addEventListener('cancel', event => { event.preventDefault(); dialog.close(); });
  dialog.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      event.preventDefault(); event.stopPropagation(); dialog.close(); return;
    }
    if (event.key !== 'Tab') return;
    event.preventDefault();
    const controls = focusables();
    if (!controls.length) return;
    const current = controls.indexOf(document.activeElement);
    const next = current < 0 ? (event.shiftKey ? controls.length - 1 : 0)
      : (current + (event.shiftKey ? -1 : 1) + controls.length) % controls.length;
    controls[next].focus();
  });
  dialog.addEventListener('click', event => {
    if (event.target.closest('a[href]')) { dialog.close(); return; }
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
  window.addEventListener('pagehide', () => { if (dialog.open) dialog.close(); });
  // BP stays manual-only: never block an arriving guest with a modal.
  if (dialog.dataset.brand === 'bp') return;
  // One shared trigger; do not interrupt anchors, another dialog, or an active form.
  const autoOpen = () => setTimeout(() => {
    if (seen || location.hash || document.visibilityState !== 'visible') return;
    if (document.activeElement?.matches('input,textarea,select,[contenteditable="true"]')) return;
    open();
  }, 1200);
  if (document.visibilityState === 'visible') autoOpen();
  else document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible') autoOpen();
  }, {once:true});
})();
