// Тест шапки БП для iPhone-симулятора (только ?hx=1): бисекция пользовательских стилей главной.
(function () {
  const q = new URLSearchParams(location.search), part = q.get('hp') || 'all';
  if (part === 'kick') { const k = () => { const a = document.querySelector('#rec1185050691 .t396__artboard'); if (a) { a.style.display = 'none'; void a.offsetHeight; a.style.display = ''; } }; [100, 1000, 2500, 4000].forEach(t => setTimeout(k, t)); window.__hx = 'hx-c kick'; return; }
  const custom = [...document.querySelectorAll('style')].filter(s => !/t396__artboard\{|tn-elem\[data-elem-id|t-rec_pt|t-container/.test(s.textContent.slice(0, 4000)) && /bp-|aud|demo-ny|bb-|#t-header|#rec1185050691/.test(s.textContent));
  const half = Math.ceil(custom.length / 2);
  const pick = part === 'all' ? custom : part === 'a' ? custom.slice(0, half) : part === 'b' ? custom.slice(half) : custom.filter((s, i) => String(i) === part);
  pick.forEach(s => s.remove());
  window.__hx = 'hx-b ' + part + ' removed ' + pick.length + '/' + custom.length;
})();
