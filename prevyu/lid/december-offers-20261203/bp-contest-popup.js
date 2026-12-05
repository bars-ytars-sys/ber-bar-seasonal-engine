(() => {
  'use strict';
  const dialog = document.getElementById('bp-contest-popup');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  const triggers = document.querySelectorAll('[data-dec-open][aria-controls="bp-contest-popup"]');
  const slides = [...dialog.querySelectorAll('[data-bp-promo-slide]')];
  const dots = [...dialog.querySelectorAll('[data-bp-index]')];
  const deck = dialog.querySelector('.dec-spotlight-deck');
  let opener, index = 0, touch;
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
    dialog.querySelector('.bp-promo-status').textContent = `Предложение ${index + 1} из ${slides.length}: ${slides[index].querySelector('h2').textContent}`;
    slides[index].querySelector('img').loading = 'eager';
    deck.scrollTop = 0;
    if (document.activeElement?.closest('[data-bp-promo-slide][hidden]')) dots[index].focus({preventScroll:true});
  }

  for (const trigger of triggers) {
    trigger.setAttribute('aria-expanded', 'false');
    trigger.addEventListener('click', event => {
      if (dialog.open || document.querySelector('dialog[open],.t-popup_show')) return;
      event.preventDefault();
      opener = trigger;
      show(Number(trigger.dataset.decSlide || 0));
      dialog.showModal();
      trigger.setAttribute('aria-expanded', 'true');
      dialog.querySelector('[autofocus]').focus({preventScroll:true});
    });
  }
  dialog.querySelector('[data-bp-prev]').addEventListener('click', () => show(index - 1));
  dialog.querySelector('[data-bp-next]').addEventListener('click', () => show(index + 1));
  dots.forEach(dot => dot.addEventListener('click', () => show(Number(dot.dataset.bpIndex))));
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
    opener?.setAttribute('aria-expanded', 'false');
    if (opener?.isConnected) opener.focus({preventScroll:true});
  });
  dialog.addEventListener('cancel', event => { event.preventDefault(); dialog.close(); });
  dialog.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      event.preventDefault(); event.stopPropagation(); dialog.close(); return;
    }
    if (event.key !== 'Tab') return;
    const controls = focusables(), first = controls[0], last = controls.at(-1);
    if (!first) { event.preventDefault(); return; }
    const current = document.activeElement;
    if (event.shiftKey && (current === first || !dialog.contains(current))) {
      event.preventDefault(); last.focus();
    } else if (!event.shiftKey && (current === last || !dialog.contains(current))) {
      event.preventDefault(); first.focus();
    }
  });
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
})();
