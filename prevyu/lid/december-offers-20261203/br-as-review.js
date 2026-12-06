(() => {
  'use strict';
  const phone = matchMedia('(max-width:639px)');
  function mount() {
    const layout = document.getElementById('br-home-layout');
    const hero = document.getElementById('br-home-start');
    const holiday = layout?.querySelector('.br-gift-slot,.br-winter-holiday');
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
    let applied = false;
    function sync() {
      if (phone.matches === applied) return;
      applied = phone.matches;
      document.body.classList.toggle('br-as-review', applied);
      if (applied) {
        holiday.before(activities);
      } else {
        parent.insertBefore(activities, next?.parentNode === parent ? next : null);
      }
    }
    phone.addEventListener('change', sync);sync();return true;
  }
  if (mount()) return;
  const observer = new MutationObserver(() => {if(mount())observer.disconnect();});
  observer.observe(document.getElementById('allrecords') || document.body,{subtree:true,childList:true});
  setTimeout(() => observer.disconnect(),20000);
})();
