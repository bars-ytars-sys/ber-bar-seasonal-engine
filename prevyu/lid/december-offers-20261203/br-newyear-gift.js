(() => {
  'use strict';
  function mount() {
    const gift = document.querySelector('#br-home-layout .br-winter-holiday');
    if (!gift) return false;
    if (gift.classList.contains('br-gift-ready')) return true;
    const photo = gift.querySelector(':scope > img');
    const body = gift.querySelector(':scope > div');
    const link = body?.querySelector('a.br-winter-primary');
    if (!photo || !body || !link) return false;
    gift.id = 'br-home-newyear';
    body.classList.add('br-gift__body');
    const picture = document.createElement('div');
    picture.className = 'br-gift__photo';photo.before(picture);picture.append(photo);
    const ribbons = document.createElement('span');
    ribbons.className = 'br-gift__ribbons';ribbons.setAttribute('aria-hidden','true');
    ribbons.innerHTML = '<span class="br-gift__ribbon-v"></span><span class="br-gift__ribbon-h"></span><span class="br-gift__bow"><i></i><b></b></span>';
    picture.append(ribbons);
    const stage = document.createElement('div');stage.className = 'br-gift__stage';
    const content = document.createElement('div');content.className = 'br-gift__content';
    content.id = 'br-newyear-gift-content';
    body.querySelectorAll(':scope > p').forEach(p => content.append(p));
    const lid = document.createElement('div');lid.className = 'br-gift__lid';
    lid.setAttribute('aria-hidden','true');
    lid.innerHTML = '<span>Ваши зимние планы — внутри</span><small>Новый год · январские каникулы</small>';
    stage.append(content,lid);link.before(stage);
    const button = document.createElement('button');
    button.type = 'button';button.className = 'br-winter-primary br-gift__open';
    button.setAttribute('aria-controls',content.id);
    button.innerHTML = 'Открыть подарок <span aria-hidden="true">→</span>';
    link.before(button);link.hidden = true;
    let opened = false;
    function open() {
      opened = true;
      button.setAttribute('aria-expanded','true');
      content.inert = false;content.removeAttribute('aria-hidden');
      gift.classList.add('br-gift-open');
      button.innerHTML = 'Посмотреть заезды <span aria-hidden="true">→</span>';
    }
    button.setAttribute('aria-expanded','false');
    content.inert = true;content.setAttribute('aria-hidden','true');
    button.addEventListener('click',() => {if (opened) link.click();else open();});
    gift.classList.add('br-gift-ready');
    // Keep the original paragraphs in the flow: opening never resizes the block.
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) open();
    return true;
  }
  if (mount()) return;
  const observer = new MutationObserver(() => {if (mount()) observer.disconnect();});
  observer.observe(document.getElementById('allrecords') || document.body,{childList:true,subtree:true});
  setTimeout(() => observer.disconnect(),20000);
})();
