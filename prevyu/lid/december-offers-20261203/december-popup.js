(() => {
  const dialog = document.querySelector('.dec-spotlight');
  if (!dialog || typeof dialog.showModal !== 'function') return;

  const sessionKey = `december-2026-contest-${dialog.dataset.brand}`;
  function open() {
    if (dialog.open || document.querySelector('dialog[open], .t-popup_show')) return;
    dialog.querySelector('img').loading = 'eager';
    dialog.showModal();
    try { sessionStorage.setItem(sessionKey, 'seen'); } catch { /* Storage is optional. */ }
  }

  dialog.querySelector('[data-dec-close]').addEventListener('click', () => dialog.close());
  dialog.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    event.preventDefault();
    event.stopPropagation();
    dialog.close();
  });
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const area = dialog.getBoundingClientRect();
    if (event.clientX < area.left || event.clientX > area.right || event.clientY < area.top || event.clientY > area.bottom) dialog.close();
  });

  if (dialog.hasAttribute('data-dec-manual')) {
    document.querySelectorAll('[data-dec-open]').forEach(button => button.addEventListener('click', open));
    return;
  }

  const {hash, searchParams} = new URL(location.href);
  if (hash || [...searchParams.keys()].some(key => !['v', 'popup'].includes(key))) return;
  let seen = false;
  try { seen = sessionStorage.getItem(sessionKey) === 'seen'; } catch { /* Storage is optional. */ }
  if (!seen || searchParams.get('popup') === 'december') setTimeout(open, 650);
})();
