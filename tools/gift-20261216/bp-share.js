 // A shared search restores criteria, never yesterday's inventory or rates.
 const tripParams = initialURL.searchParams;
 const sharedTrip = tripParams.has('arrival') && !tripParams.has('house') && !tripParams.has('onlyrooms');
 if (sharedTrip) {
  mode = 'dates';
  if (returning) {
   const filters = (tripParams.get('filters') || '').split(',');
   for (const key of Object.keys(S.filterLabels)) state[key] = filters.includes(key);
  }
 }

 function selectionURL() {
  const url = new URL('./', location.href);
  const q = url.searchParams;
  q.set('arrival', state.arrival);
  q.set('departure', state.departure);
  q.set('adults', state.adults);
  if (state.children.length) q.set('children', JSON.stringify(state.children));
  const keys = S.activeFilters(state).map(f => f.key);
  if (keys.length) q.set('filters', keys.join(','));
  url.hash = 'bb-stay';
  return url;
 }

 function syncSelectionURL(trip) {
  const url = new URL(location.href);
  for (const k of ['arrival','departure','adults','children','filters','house','onlyrooms','dfrom','dto']) {
   url.searchParams.delete(k);
  }
  if (trip) {
   trip.searchParams.forEach((v,k) => url.searchParams.set(k,v));
   url.hash = trip.hash;
  }
  if (url.href !== location.href) history.replaceState(history.state, '', url);
 }

 function mountShare() {
  const actions = section.querySelector('.bpds-result-actions');
  actions.insertAdjacentHTML('afterbegin', `
   <button type="button" class="bst-secondary" data-share-trip hidden>
    <svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="13" height="13" rx="3"/><path d="M16 5V4a2 2 0 0 0-2-2H5a3 3 0 0 0-3 3v9a2 2 0 0 0 2 2h1"/></svg>
    <span role="status" aria-live="polite">Скопировать ссылку</span>
   </button>`);
  const head = section.querySelector('.bpds-results-head');
  head.insertAdjacentHTML('afterend', `<label class="bpds-copy-fallback" hidden>Скопируйте ссылку на подборку вручную
   <input type="text" readonly autocomplete="off"></label>`);
  const button = actions.querySelector('[data-share-trip]');
  const label = button.querySelector('span');
  const manual = section.querySelector('.bpds-copy-fallback');
  const field = manual.querySelector('input');
  let timer;
  function reset() {
   clearTimeout(timer);
   label.textContent = 'Скопировать ссылку';
   manual.hidden = true;
   field.value = '';
  }
  button.addEventListener('click', async () => {
   if (button.hidden || searching || !results) return;
   reset();
   const version = requestVersion, link = selectionURL().href;
   try {
    await navigator.clipboard.writeText(link);
    if (version !== requestVersion) return;
    label.textContent = 'Ссылка скопирована';
    timer = setTimeout(reset, 2800);
   } catch {
    if (version !== requestVersion) return;
    manual.hidden = false;
    field.value = link;
    field.focus();
    field.select();
    field.setSelectionRange(0, link.length);
   }
  });
  field.addEventListener('click', () => field.select());
  return show => {
   button.hidden = !show;
   if (!show) reset();
  };
 }
 let showShare;
