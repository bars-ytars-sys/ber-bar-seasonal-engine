(() => {
  'use strict';
  function apply() {
    const layout = document.getElementById('br-home-layout');
    const hero = document.getElementById('br-home-start');
    const holiday = layout?.querySelector('.br-winter-holiday');
    const activities = document.getElementById('br-home-activities')?.closest('.brh-wide-bg');
    if (!hero || !holiday || !activities) return false;
    if (document.body.classList.contains('br-as-review')) return true;
    document.body.classList.add('br-as-review');
    holiday.before(activities);
    holiday.id = 'br-home-newyear';
    holiday.classList.add('br-as-gift');
    const photo = holiday.querySelector(':scope > img');
    if (photo) {
      const wrap = document.createElement('div');
      wrap.className = 'br-as-gift__photo';
      photo.before(wrap);
      wrap.append(photo);
      const ribbon = document.createElement('span');
      ribbon.className = 'br-as-gift__ribbon';
      ribbon.setAttribute('aria-hidden', 'true');
      ribbon.innerHTML = '<i></i>';
      wrap.append(ribbon);
    }
    const link = holiday.querySelector('.br-winter-primary');
    if (link) link.innerHTML = 'Открыть подарок <span aria-hidden="true">→</span>';
    return true;
  }
  if (apply()) return;
  const observer = new MutationObserver(() => { if (apply()) observer.disconnect(); });
  observer.observe(document.getElementById('allrecords') || document.body, {subtree:true,childList:true});
  setTimeout(() => observer.disconnect(), 20000);
})();
