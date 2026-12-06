(() => {
  'use strict';
  // The house photo in the native "choose a house" block was not a link; open the chosen house.
  const rec = document.getElementById('rec2851363001');
  if (!rec) return;
  const pages = {
    'барилоче': '/doma/bariloche', 'сканди': '/doma/scandi', 'панорама': '/doma/panorama', 'шале': '/doma/chalet',
    'сфера': '/doma/sfera', 'холидей хаус': '/doma/holidayhouse'
  };
  let current = 'барилоче';
  const go = path => {
    const a = document.createElement('a');
    a.href = 'https://ecobr.ru' + path;
    a.hidden = true;
    document.body.append(a);
    setTimeout(() => a.click(), 0); // let the demo router rewrite the link first
  };
  rec.addEventListener('click', event => {
    const button = event.target.closest('[data-elem-type="button"]');
    if (button) {
      const name = button.textContent.trim().toLowerCase();
      if (name && !/посмотреть/.test(name)) current = name;
      return;
    }
    const shape = event.target.closest('[data-elem-type="shape"]');
    const atom = shape?.querySelector('.tn-atom');
    if (!atom || shape.getBoundingClientRect().width < 150 || !/url\(/.test(getComputedStyle(atom).backgroundImage)) return;
    go(pages[current] || '/doma');
  });
  const style = document.createElement('style');
  style.textContent = '#rec2851363001 [data-elem-type="shape"] .tn-atom[style*="url("],#rec2851363001 [data-elem-type="shape"] .tn-atom{cursor:pointer}';
  document.head.append(style);
})();
