(() => {
  const dialog = document.querySelector('.dec-spotlight');
  if (!dialog || typeof dialog.showModal !== 'function') return;

  const slides = [...dialog.querySelectorAll('[data-dec-slide]')];
  const buttons = [...dialog.querySelectorAll('[data-dec-index]')];
  const toggle = dialog.querySelector('[data-dec-toggle]');
  const close = dialog.querySelector('[data-dec-close]');
  const reducesMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const sessionKey = `december-2026-${dialog.dataset.brand}`;
  const interval = 9000;
  let current = 0;
  let timer;
  let playing = !reducesMotion;

  function updateTimer() {
    clearTimeout(timer);
    toggle.setAttribute('aria-label', playing ? 'Пауза' : 'Автолистание');
    toggle.firstElementChild.textContent = playing ? '⏸' : '▶';
    toggle.setAttribute('aria-pressed', String(playing));
    if (playing && dialog.open) timer = setTimeout(() => select(current + 1), interval);
  }

  function select(index) {
    current = (index + slides.length) % slides.length;
    for (const [at, slide] of slides.entries()) {
      slide.hidden = at !== current;
      if (at === current) buttons[at].setAttribute('aria-current', 'true');
      else buttons[at].removeAttribute('aria-current');
    }
    updateTimer();
  }

  function open() {
    if (dialog.open || document.querySelector('dialog[open], .t-popup_show')) return;
    playing = !reducesMotion;
    dialog.showModal();
    for (const photo of dialog.querySelectorAll('img')) photo.loading = 'eager';
    select(0);
    try { sessionStorage.setItem(sessionKey, 'seen'); } catch { /* Storage is optional. */ }
  }

  function pause() {
    playing = false;
    updateTimer();
  }

  for (const [index, button] of buttons.entries()) {
    button.addEventListener('click', () => { pause(); select(index); });
  }
  dialog.querySelector('[data-dec-next]').addEventListener('click', () => { pause(); select(current + 1); });
  toggle.addEventListener('click', () => { playing = !playing; updateTimer(); });
  close.addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => clearTimeout(timer));
  dialog.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      event.preventDefault();
      event.stopPropagation();
      dialog.close();
      return;
    }
    if (!['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    pause();
    select(current + (event.key === 'ArrowRight' ? 1 : -1));
  });
  dialog.addEventListener('focusin', event => {
    if (event.target.closest('[data-dec-slide]')) pause();
  });
  dialog.addEventListener('click', event => {
    if (event.target === dialog) {
      const area = dialog.getBoundingClientRect();
      if (event.clientX < area.left || event.clientX > area.right || event.clientY < area.top || event.clientY > area.bottom) dialog.close();
    }
    const link = event.target.closest('[data-dec-details]');
    if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const card = document.getElementById(link.hash.slice(1));
    const details = card?.querySelector('details');
    if (!details) return;
    event.preventDefault();
    dialog.close();
    details.open = true;
    requestAnimationFrame(() => {
      card.scrollIntoView({block:'start'});
      details.querySelector('summary').focus({preventScroll:true});
    });
  });
  for (const launch of document.querySelectorAll('[data-dec-launch]')) {
    launch.addEventListener('click', event => { event.preventDefault(); open(); });
  }
  const {hash, searchParams} = new URL(location.href);
  if (hash || [...searchParams.keys()].some(key => !['v', 'popup'].includes(key))) return;
  let seen = false;
  try { seen = sessionStorage.getItem(sessionKey) === 'seen'; } catch { /* Storage is optional. */ }
  if (!seen || searchParams.get('popup') === 'december') setTimeout(open, 650);
})();
