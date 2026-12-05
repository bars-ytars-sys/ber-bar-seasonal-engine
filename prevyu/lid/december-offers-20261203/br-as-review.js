(() => {
  'use strict';
  const phone = matchMedia('(max-width:639px)');
  function mount() {
    const layout = document.getElementById('br-home-layout');
    const hero = document.getElementById('br-home-start');
    const holiday = layout?.querySelector('.br-winter-holiday');
    const activities = document.getElementById('br-home-activities')?.closest('.brh-wide-bg');
    if (!hero || !holiday || !activities) return false;
    const picture = hero.querySelector('.brx__slide[data-k="house"]');
    if (picture && !picture.querySelector('[data-br-portrait]')) {
      const source = document.createElement('source');
      source.media = '(max-width:639px)';source.type = 'image/webp';
      source.srcset = 'media/br-hero-portrait-20261205.webp';
      source.dataset.brPortrait = '';picture.prepend(source);
    }
    const parent = activities.parentNode, next = activities.nextSibling;
    const link = holiday.querySelector('.br-winter-primary');
    const originalLink = link?.innerHTML, originalId = holiday.getAttribute('id');
    let applied = false, wrap;
    function sync() {
      if (phone.matches === applied) return;
      applied = phone.matches;
      document.body.classList.toggle('br-as-review', applied);
      if (applied) {
        holiday.before(activities);
        holiday.id = 'br-home-newyear';
        holiday.classList.add('br-as-gift');
        const photo = holiday.querySelector(':scope > img');
        if (photo) {
          wrap = document.createElement('div');wrap.className = 'br-as-gift__photo';
          photo.before(wrap);wrap.append(photo);
          const ribbon = document.createElement('span');ribbon.className = 'br-as-gift__ribbon';
          ribbon.setAttribute('aria-hidden','true');ribbon.innerHTML = '<i></i>';wrap.append(ribbon);
        }
        if (link) link.innerHTML = 'Открыть подарок <span aria-hidden="true">→</span>';
      } else {
        parent.insertBefore(activities, next?.parentNode === parent ? next : null);
        holiday.classList.remove('br-as-gift');
        if (originalId === null) holiday.removeAttribute('id');else holiday.id = originalId;
        if (wrap) {wrap.before(wrap.querySelector('img'));wrap.remove();wrap = null;}
        if (link) link.innerHTML = originalLink;
      }
    }
    phone.addEventListener('change', sync);sync();return true;
  }
  if (mount()) return;
  const observer = new MutationObserver(() => {if(mount())observer.disconnect();});
  observer.observe(document.getElementById('allrecords') || document.body,{subtree:true,childList:true});
  setTimeout(() => observer.disconnect(),20000);
})();
