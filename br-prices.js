/* BR prices (ecobr.ru), loaded by w.js. Owner sheet «БР с 09.12.26 СПЕЦ», 09.12.2026.
   Edit only DATA below: [old shown on the site, current] per night, weekdays (вс–чт) / Fri–Sat.
   old === now → no strike-through. HOT applies until 18.12.2026 inclusive (Moscow). */
(() => {
  'use strict';
  const HOT_END = Date.UTC(2026, 11, 18, 21, 0);   // 19.12 00:00 Moscow
  const SALE_END = Date.UTC(2027, 0, 31, 21, 0);   // strike-through until 31.01.2027
  const RENAME = [[/(^|[^А-Яа-яЁё])Хаус-4(?! Тиффани)/g, '$1Хаус-4 Тиффани'], [/(^|[^А-Яа-яЁё])ХАУС-4(?! ТИФФАНИ)/g, '$1ХАУС-4 ТИФФАНИ'], [/(^|[^А-Яа-яЁё])хаус-4(?! Тиффани)/g, '$1хаус-4 Тиффани']];
  // slug: [name, weekday [old, now], weekend [old, now], hot [weekday, weekend] | null]
  const DATA = {
    'bariloche':         ['Барилоче',            [22000, 22000], [30000, 30000]],
    'panorama':          ['Панорама',            [18000, 18000], [25000, 25000]],
    'chalet':            ['Шале',                [16500, 14000], [20900, 20900]],
    'scandi':            ['Сканди',              [16500, 14000], [20900, 20900]],
    'holidayhouse':      ['Холидей хаус',        [13200, 13000], [18700, 18700]],
    'sfera':             ['Сфера',               [12100, 12100], [17600, 17600]],
    'baus-1':            ['Баус-1',              [13200, 13200], [16500, 16500]],
    'baus-2':            ['Баус-2',              [13200, 13200], [16500, 16500], [10000, 12000]],
    'baus-3':            ['Баус-3',              [13200, 13200], [16500, 16500]],
    'aframe-neo':        ['А-фрейм НЕО',         [11000, 11000], [17600, 17600]],
    'aframe-white':      ['А-фрейм белый',       [12100, 10000], [17600, 14000]],
    'aframe-black':      ['А-фрейм черный',      [12100, 10000], [17600, 14000]],
    'aframe-luxe-white': ['А-фрейм люкс белый',  [14300, 11000], [17600, 17600], [10000, 13000]],
    'aframe-luxe-black': ['А-фрейм люкс черный', [14300, 11000], [17600, 17600], [10000, 13000]],
    'house-1':           ['Хаус-1',              [11000, 11000], [18700, 15000]],
    'house-2':           ['Хаус-2',              [11000, 11000], [18700, 15000]],
    'house-3':           ['Хаус-3',              [11000, 11000], [18700, 15000], [9000, 14000]],
    'house-4':           ['Хаус-4',              [11000, 11000], [18700, 15000]],
    'barn-1':            ['Барнхаус-1',          [14300, 13000], [18700, 16000], [12000, 15000]],
    'barn-2':            ['Барнхаус-2',          [14300, 13000], [18700, 16000], [12000, 15000]],
    'barn-3':            ['Барнхаус-3',          [14300, 13000], [18700, 16000]],
    'barn-4':            ['Барнхаус-4',          [14300, 13000], [18700, 16000]]
  };
  // House-type plaques on the home page: which houses each type covers.
  const TYPES = {'А-ФРЕЙМ': /^aframe/, 'БАУС': /^baus/, 'ХАУС': /^house/, 'БАРНХАУС': /^barn/, 'ШАЛЕ': /^chalet$/, 'СКАНДИ': /^scandi$/,
    'ХОЛИДЕЙ': /^holidayhouse$/, 'СФЕРА': /^sfera$/, 'ПАНОРАМА': /^panorama$/, 'БАРИЛОЧЕ': /^bariloche$/};

  const now = Date.now();
  const hot = now < HOT_END, sale = now < SALE_END;
  const rub = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  // [old, current] for slug and day kind (0 weekday, 1 weekend); old === current when nothing to strike.
  const price = (slug, k) => {
    const d = DATA[slug]; if (!d) return null;
    const [o, n] = d[1 + k], cur = hot && d[3] ? d[3][k] : n;
    return [sale || cur !== n ? o : cur, cur];
  };
  const bySlugName = Object.fromEntries(Object.entries(DATA).map(([s, d]) => [d[0].toUpperCase().replace(/Ё/g, 'Е'), s]));
  const slugOfName = t => bySlugName[(t || '').trim().replace(/\s+Тиффани$/i, '').toUpperCase().replace(/Ё/g, 'Е').replace(/A/g, 'А')];
  const set = (el, html) => { if (!el) return; el.setAttribute('data-hot', ''); /* old T123 plaque script skips [data-hot] */ if (el.dataset.bbpSrc !== html || el.innerHTML !== el.dataset.bbpOut) { el.innerHTML = html; el.dataset.bbpSrc = html; el.dataset.bbpOut = el.innerHTML; } };
  const strike = (o, n, unit) => o > n ? `<s class="bbp-old">от ${rub(o)} ₽</s> от ${rub(n)} ₽${unit}` : `от ${rub(n)} ₽${unit}`;

  function housePage() {
    const m = location.pathname.match(/^\/doma\/([a-z0-9-]+)\/?$/); if (!m || !DATA[m[1]]) return;
    [['tn_text_1697124384575', 0], ['tn_text_1766524506640000007', 1]].forEach(([field, k]) => {
      const [o, n] = price(m[1], k);
      document.querySelectorAll(`.tn-atom[field="${field}"]`).forEach(atom => {
        const span = atom.querySelector('span'); if (!span) return;
        const want = ' ' + rub(n).replace(/ /g, ' ') + ' ';
        if (span.textContent !== want) span.textContent = want;
        let s = atom.querySelector('.hp-old');
        if (o > n) { if (!s) { s = document.createElement('s'); s.className = 'hp-old'; atom.appendChild(s); } s.textContent = rub(o).replace(/ /g, ' ') + ' руб.'; }
        else if (s) s.remove();
      });
    });
  }

  function homeCards() {
    document.querySelectorAll('.brh-house, .brp-card').forEach(card => {
      const slug = card.querySelector('[data-br-book-house]')?.dataset.brBookHouse
        || (card.querySelector('a[href*="/doma/"]')?.getAttribute('href') || '').split('?')[0].split('/').filter(Boolean).pop();
      if (!DATA[slug]) return;
      const [o, n] = price(slug, 0);
      set(card.querySelector('.aud-price'), 'в будни ' + (o > n ? `<s>от ${rub(o)} ₽</s> от <b>${rub(n)} ₽</b>` : `от <b>${rub(n)} ₽</b>`) + ' за ночь');
      const mark = card.querySelector('.br-hot-mark');
      if (mark) { if (hot && DATA[slug][3]) { const t = 'Горячее предложение · от ' + rub(DATA[slug][3][0]) + ' ₽'; if (mark.textContent !== t) mark.textContent = t; } else mark.remove(); }
    });
  }

  function catalog() {
    document.querySelectorAll('.t-store__card').forEach(card => {
      const slug = slugOfName(card.querySelector('.t-store__card__title')?.textContent);
      const el = card.querySelector('.цена-будни'); if (!slug || !el) return;
      const [o, n] = price(slug, 0); set(el, 'в будни ' + strike(o, n, '/ночь'));
    });
  }

  function plaques() {
    const block = document.getElementById('rec2851363001'); if (!block) return;
    block.querySelectorAll('.цена-плашка').forEach(s => {
      const e = s.closest('.t396__elem'), id = e ? e.getAttribute('data-elem-id') : '';
      const name = id === '1765742137271' ? block.querySelector('.t396__elem[data-elem-id="1765741865672"]')
        : block.querySelector(`.t396__elem[data-elem-type="text"][data-elem-id^="${id.slice(0, 12)}"][data-elem-id$="000006"]`);
      const type = (name?.textContent || '').trim().toUpperCase().replace(/A/g, 'А');
      const re = TYPES[Object.keys(TYPES).find(t => type.startsWith(t) && !(t === 'ХАУС' && type.startsWith('ХОЛИДЕЙ')))] || null;
      if (!re) return;
      const ps = Object.keys(DATA).filter(x => re.test(x)).map(x => price(x, 0));
      const o = Math.min(...ps.map(p => p[0])), n = Math.min(...ps.map(p => p[1]));
      set(s, 'в будни ' + strike(o, n, '/ночь'));
    });
  }

  function special() {
    document.querySelectorAll('.dec-hot-prices li').forEach(li => {
      const slug = slugOfName(li.querySelector('a')?.textContent); if (!slug || !DATA[slug][3]) return;
      const strong = li.querySelector('strong'); if (!strong) return;
      const t = rub(DATA[slug][3][0]) + ' ₽ / ' + rub(DATA[slug][3][1]) + ' ₽';
      if (strong.textContent !== t) strong.textContent = t;
    });
  }

  function rename(root) {
    const w = document.createTreeWalker(root || document.body, NodeFilter.SHOW_TEXT, {acceptNode: n =>
      /хаус-4/i.test(n.nodeValue) && !n.parentElement.closest('script,style,textarea') ? 1 : 2});
    const list = []; while (w.nextNode()) list.push(w.currentNode);
    list.forEach(n => { let v = n.nodeValue; RENAME.forEach(([re, to]) => { v = v.replace(re, to); }); if (v !== n.nodeValue) n.nodeValue = v; });
  }

  function run() { housePage(); homeCards(); catalog(); plaques(); special(); rename(); }
  const css = document.createElement('style');
  css.textContent = '.hp-old{position:absolute;left:0;bottom:100%;margin-bottom:4px;font:500 16px/1 TildaSans,Arial,sans-serif;color:#7d8481;text-decoration:line-through;text-decoration-color:#c0392b;text-decoration-thickness:2px;white-space:nowrap;text-transform:none}'
    + 's.bbp-old,.aud-price s{text-decoration-color:#c0392b;text-decoration-thickness:2px;opacity:.75}';
  document.head.append(css);
  const start = () => {
    run();
    let t; const mo = new MutationObserver(() => { clearTimeout(t); t = setTimeout(run, 150); });
    mo.observe(document.body, {childList: true, subtree: true});
    setTimeout(() => { mo.disconnect(); run(); }, 20000);
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start, {once: true}); else start();
  window.addEventListener('load', run);
})();
