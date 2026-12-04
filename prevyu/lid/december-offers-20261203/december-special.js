(() => {
  const sections = new Set(['offers-december','offer-contest','offer-romantic']);
  const anchor = location.hash.slice(1);
  if (!sections.has(anchor)) return;
  const section = document.getElementById(anchor);
  if (!section) return;
  const details = section.querySelector('details');
  if (anchor !== 'offers-december' && details) details.open = true;
  function scrollToOffer() {
    if (location.hash !== `#${anchor}` || !section.getClientRects().length) return;
    section.scrollIntoView({block:'start',behavior:'instant'});
  }
  window.addEventListener('tildatab:change', scrollToOffer, {once:true});
  window.addEventListener('load', () => document.fonts.ready.then(scrollToOffer), {once:true});
})();
