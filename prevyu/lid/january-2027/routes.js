// Some menu items appear after Tilda starts. Keep demo navigation in the same tab.
(() => {
  const source = window.giftRoute;
  const demo = new URL('./', location.href);
  function route(link) {
    if (!link || link.protocol !== 'https:' && link.protocol !== 'http:') return;
    const raw = link.getAttribute('href');
    if (!raw || raw.startsWith('#')) return;
    const u = new URL(link.href);
    if (u.origin === source.origin || (u.origin === location.origin && /^\/(?!\/)/.test(raw))) {
      if (/^\/(special\/?)?$/.test(u.pathname)) {
        const to = new URL(u.pathname === '/' ? './' : 'special.html', demo);
        to.hash = u.hash;
        to.search = u.search;
        link.href = to.href;
        link.removeAttribute('target');
      } else if (u.origin === location.origin) {
        link.href = new URL(raw, source).href;
      }
    }
    if (link.href.startsWith(demo.href+'order/') || link.href.startsWith(demo.href+'special.html')) link.removeAttribute('target');
  }
  document.addEventListener('DOMContentLoaded', () => document.querySelectorAll('a[href]').forEach(route));
  for (const type of ['pointerdown','click','focusin','contextmenu']) {
    document.addEventListener(type, e => route(e.target.closest?.('a[href]')), true);
  }
})();
