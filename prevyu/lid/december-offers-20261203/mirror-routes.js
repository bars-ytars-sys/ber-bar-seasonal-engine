(() => {
  'use strict';
  const site = window.DecemberDemoSite;
  const origin = site === 'br' ? 'https://ecobr.ru' : 'https://barskie-polya.ru';
  const files = site === 'br'
    ? {'/':'br.html','/special':'br-special.html','/doma':'br-catalog.html'}
    : {'/':'bp.html','/special':'bp-special.html','/houses':'bp-catalog.html'};
  function link(anchor) {
    const raw = anchor.getAttribute('href');
    if (!raw || /^(?:#|tel:|mailto:|javascript:|data:)/.test(raw)) return;
    let url; try { url = new URL(raw, location.href); } catch { return; }
    // GitHub-hosted certificates and other project pages keep their actual host.
    if (url.origin === location.origin && url.pathname.startsWith('/ber-bar-seasonal-engine/')) return;
    const path = url.pathname.replace(/\/$/,'') || '/';
    if (url.origin !== origin && !(url.origin === location.origin && (raw.startsWith('/') || path === '/new-year' || path === '/privacy'))) return;
    const target = files[path] ? new URL(files[path], new URL('.',location.href)) : new URL(url.pathname,origin);
    target.search = url.search; target.hash = url.hash;
    if (anchor.href !== target.href) anchor.href = target.href;
  }
  const HOT = {'aframe-luxe-white':11000,'baus-2':10000,'house-3':9000,'aframe-luxe-black':9000,'barn-1':11000,'barn-2':11000};
  function marks(root) {
    // 08.12: BR has no «Романтик» offer any more.
    const romantic = slug => site === 'br' ? false : /^(?:river|garden)/.test(slug);
    const selector='.brh-house,.brp-card,.bph-card';
    const cards=[...(root.matches?.(selector)?[root]:[]),...(root.querySelectorAll?.(selector)||[])];
    for (const card of cards) {
      const button = card.querySelector('[data-br-book-house]');
      const href = card.querySelector('a[href*="/doma/"],a[href*="/rivers/"],a[href*="/gardens/"]')?.href;
      const slug = button?.dataset.brBookHouse || (href ? new URL(href).pathname.split('/').filter(Boolean).at(-1) : '');
      // 08.12: BR «Горячее предложение» — badge on the 6 promo houses (home cards, catalog, planner).
      const hot = site === 'br' ? HOT[slug] : 0;
      if ((!romantic(slug) && !hot) || card.querySelector('.dec-romantic-mark')) continue;
      const label = document.createElement('span');label.className='dec-romantic-mark'+(hot?' dec-hot-mark':'');
      label.textContent = hot ? 'Горячее предложение · от ' + String(hot).replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0') + '\u00a0₽' : 'Участвует в «Романтике»';
      (card.querySelector('.brh-house__badges,.brp-photo') || card.querySelector('a')).append(label);
    }
  }
  const scan = root => {
    if (root.matches?.('a[href]')) link(root);
    root.querySelectorAll?.('a[href]').forEach(link);marks(root);
  };
  scan(document);
  new MutationObserver(records => {
    for (const record of records) {
      if (record.type === 'attributes') link(record.target);
      else for (const node of record.addedNodes) if (node.nodeType === 1) scan(node);
    }
  }).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['href']});
})();
