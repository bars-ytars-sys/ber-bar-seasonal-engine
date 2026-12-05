(() => {
  const template = document.getElementById('br-home-gift-template');
  const record = document.getElementById('rec4153838101');
  if (!template || !record) return;
  const observer = new MutationObserver(keepCard);
  function keepCard() {
    const row = record.querySelector('#st-row');
    if (!row) return;
    if (!row.querySelector('a[aria-label="Подарочный сертификат"]')) {
      const card = template.content.firstElementChild.cloneNode(true);
      const photo = card.querySelector('[data-f]');
      photo.style.backgroundImage = `url("${photo.dataset.f}")`;
      row.append(card);
    }
    // The winter stories replace the original row once after loading.
    if (!row.querySelector('[data-s="baggi"]')) observer.disconnect();
  }
  observer.observe(record, {subtree:true,childList:true});
  keepCard();
})();
