 // The catalogue is a preview, never a claim about availability.
 function mountCatalogue() {
  const block = document.createElement('div');
  block.className = 'bpds-catalogue';
  block.hidden = true;
  block.innerHTML = `
   <div class="bpds-catalogue-bar">
    <h3 id="bpds-homes-label">Наши дома</h3>
    <a class="bpds-catalogue-link" href="${catalogueHref}">Весь каталог <span aria-hidden="true">→</span></a>
    <button type="button" aria-controls="bpds-homes" aria-label="Предыдущие дома" data-step="-1" disabled>‹</button>
    <button type="button" aria-controls="bpds-homes" aria-label="Следующие дома" data-step="1">›</button>
   </div>
   <div class="bpds-homes" id="bpds-homes" role="group" aria-labelledby="bpds-homes-label"></div>
   <p class="bpds-no-homes" hidden>По этим параметрам домов нет. Измените число гостей или удобства.</p>`;
  section.querySelector('.bpds-results-head').before(block);
  const rail = block.querySelector('.bpds-homes');
  const [prev,next] = block.querySelectorAll('[data-step]');
  const sync = () => {
   const max = rail.scrollWidth - rail.clientWidth;
   prev.hidden = next.hidden = max < 2;
   prev.disabled = rail.scrollLeft < 2;
   next.disabled = rail.scrollLeft >= max - 2;
  };
  rail.addEventListener('scroll',sync,{passive:true});
  new ResizeObserver(sync).observe(rail);
  for (const arrow of [prev,next]) {
   arrow.addEventListener('click', () => {
    if (rail.children.length < 2) return;
    const step = rail.children[1].offsetLeft - rail.children[0].offsetLeft;
    const count = Math.max(1,Math.floor((rail.clientWidth+16)/step));
    rail.scrollBy({left:Number(arrow.dataset.step)*step*count,
     behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
   });
  }
  rail.addEventListener('click',e=>{
   const tile=e.target.closest('[data-pick-house]');
   if (!tile) return;
   setMode('houses',tile.dataset.pickHouse);
   const card=section.querySelector('.bst-grid [data-house]');
   if (!card) return;
   // The existing card enhancer folds its calendar into a dialog after render.
   requestAnimationFrame(()=>{
    if (!card.isConnected) return;
    card.scrollIntoView({block:'center',behavior:'instant'});
    card.querySelector('[data-calendar-open]')?.focus({preventScroll:true});
   });
  });
  let current;
  return list => {
   block.hidden = !list;
   section.querySelector('.bpds-results-head').hidden = !!list;
   if (!list) return;
   const key = list.map(h=>h.id).join(',');
   if (current === key) return;
   current = key;
   block.querySelector('.bpds-no-homes').hidden = !!list.length;
   rail.innerHTML = list.map(h=>`
    <button class="bpds-home" type="button" data-pick-house="${esc(h.id)}" aria-label="Выбрать дом ${esc(h.name)}, до ${h.capacity} гостей">
     <img src="${esc(h.image)}" srcset="${esc(h.imageSources || h.image)}" sizes="(max-width:600px) 57vw, (max-width:960px) 37vw, 290px" alt="" loading="lazy" decoding="async">
     <span>${esc(h.name)}<small>До ${h.capacity} гостей</small></span>
    </button>`).join('');
   rail.scrollLeft=0;
   sync();
  };
 }
 let showCatalogue;
