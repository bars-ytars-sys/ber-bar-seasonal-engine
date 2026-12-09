// Тест шапки БП для iPhone-симулятора (только ?hx=1): бисекция пользовательских стилей главной.
(function () {
  const q = new URLSearchParams(location.search), part = q.get('hp') || 'all';
  if (part === 'fix') { const st = document.createElement('style'); st.textContent = '@media (max-width:959px){#t-header.zindex-annexx,#rec1185050691.zindex-annexx{z-index:auto!important}}'; document.head.appendChild(st); window.__hx = 'hx-e fix'; return; }
  if (part === 'kick') { const k = () => { const a = document.querySelector('#rec1185050691 .t396__artboard'); if (a) { a.style.display = 'none'; void a.offsetHeight; a.style.display = ''; } }; [100, 1000, 2500, 4000].forEach(t => setTimeout(k, t)); window.__hx = 'hx-c kick'; return; }
  const custom = [...document.querySelectorAll('style')].filter(s => !/t396__artboard\{|tn-elem\[data-elem-id|t-rec_pt|t-container/.test(s.textContent.slice(0, 4000)) && /bp-|aud|demo-ny|bb-|#t-header|#rec1185050691/.test(s.textContent));
  const half = Math.ceil(custom.length / 2);
  const rg = /^r(\d+)-(\d+)$/.exec(part);
  const pick = rg ? custom.slice(+rg[1], +rg[2] + 1) : part === 'all' ? custom : part === 'a' ? custom.slice(0, half) : part === 'b' ? custom.slice(half) : custom.filter((s, i) => String(i) === part);
  pick.forEach(s => s.remove());
  window.__hxlist = pick.map(s => (s.id || '') + ':' + s.textContent.replace(/\s+/g, ' ').slice(0, 60));
  window.__hx = 'hx-d ' + part + ' removed ' + pick.length + '/' + custom.length + ' :: ' + window.__hxlist.join(' | ').slice(0, 700);
})();
