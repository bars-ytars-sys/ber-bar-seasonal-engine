(() => {
  if (new URLSearchParams(location.search).get('offer') !== 'romantic') return;

  const title = 'Дома по предложению «Романтик»';
  const bp = document.querySelector('.bph-catalog');
  if (bp) {
    for (const card of bp.querySelectorAll('.bph-grid > .bph-card')) {
      if (!card.querySelector('.dec-romantic-mark')) card.remove();
    }
    bp.querySelector('h1').textContent = title;
    bp.querySelector('h1 + p')?.remove();
  } else {
    const heading = document.querySelector('#rec1737953811 h1');
    if (!heading) return;
    heading.textContent = title;
    const description = document.querySelector('[field="tn_text_1765741547062000001"]');
    if (description) description.textContent = 'Баусы и А-фреймы для отдыха вдвоём';
    document.getElementById('br-catalog-directory')?.remove();
  }
  document.title = `Демо — ${title}`;
})();
