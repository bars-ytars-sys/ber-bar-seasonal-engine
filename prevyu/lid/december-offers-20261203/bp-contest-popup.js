(() => {
  'use strict';
  const dialog = document.getElementById('bp-contest-popup');
  if (!dialog || typeof dialog.showModal !== 'function') return;
  const triggers = document.querySelectorAll('[data-dec-open][aria-controls="bp-contest-popup"]');
  let opener;
  const focusables = () => [...dialog.querySelectorAll('button,a[href],summary,[tabindex]:not([tabindex="-1"])')]
    .filter(element => !element.disabled && element.getClientRects().length && getComputedStyle(element).visibility !== 'hidden');

  for (const trigger of triggers) {
    trigger.setAttribute('aria-expanded', 'false');
    trigger.addEventListener('click', () => {
      if (dialog.open || document.querySelector('dialog[open],.t-popup_show')) return;
      opener = trigger;
      dialog.querySelector('img').loading = 'eager';
      dialog.showModal();
      trigger.setAttribute('aria-expanded', 'true');
      dialog.querySelector('[autofocus]').focus({preventScroll:true});
    });
  }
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
