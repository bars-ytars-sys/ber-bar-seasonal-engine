(() => {
  'use strict';
  // БП audit demo (08.12): changes from the site audit, layered over the December home demo (bp.html).
  // Owner 08.12: breakfast for two included all December for new check-ins; the tub is never «included» (tub gift card is off for now).
  const A = 'https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/demo/assets/';
  const W = A + 'bp-winter-20261124/';
  const REVIEWS = 'https://yandex.ru/maps/org/barskiye_polya/218830724182/reviews/';
  const TG = 'https://t.me/bazabarskie_polya';
  const PHONE = '+74951503908', PHONE_TXT = '+7 (495) 150-39-08';
  // Weekday (Sun–Thu) / Fri–Sat minimum prices per night, Bnovo min_prices for Dec–Feb checked 08.12
  // (Шале, Барский, Барнхаус 2, Ривер 1, Гарден 3, Гарден 5; the house pages still show old 8 000 / 11 000).
  const PRICES = {
    chalet: [16000, 20000], barski: [14300, 18700], barnhause1: [14300, 18700], barnhause2: [14300, 18700],
    river1: [9900, 15400], river2: [9900, 15400], river3: [9900, 15400], river4: [9900, 15400], river5: [9900, 15400], river6: [9900, 15400],
    garden1: [9900, 15400], garden2: [9900, 15400], garden3: [9900, 15400], garden4: [9900, 15400], garden5: [9900, 15400]
  };
  const MIN = Math.min(...Object.values(PRICES).map(p => p[0]));
  const rub = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' ₽';
  window.BPAuditPrice = h => {
    const p = PRICES[h && h.id];
    return p ? `будни от <strong>${rub(p[0])}</strong> · пт–сб от ${rub(p[1])} за ночь` : '';
  };
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; return e; };
  const $ = (s, r = document) => r.querySelector(s);
  const norm = t => (t || '').replace(/\s+/g, ' ').trim();

  function hero() {
    const title = $('#bp-production-hero .bp-calm__title');
    if (!title) return;
    const want = 'Свой дом в лесу, <span class="bp-calm__accent bp-calm__accent--lit">в часе от Москвы</span>';
    if (title.dataset.audit !== '1' || !/в часе от Москвы/.test(title.textContent)) { title.innerHTML = want; title.dataset.audit = '1'; }
    const lead = $('#bp-production-hero .bp-calm__lead');
    if (lead && !/15 уютных домов/.test(lead.textContent)) {
      // Owner 08.12 20:00: text of the first screen, word for word.
      lead.innerHTML = '15 уютных домов на 2–6 гостей. У каждого — мангал и банный чан<span class="bp-calm__lead-more">, в отдельных — своя баня и закрытая территория</span>. Будни — от 8&nbsp;000&nbsp;₽ за ночь, <b class="aud-lead-hl">завтраки включены</b>.<span class="bp-calm__lead-more"> Новорижское шоссе.</span>';
    }
    if (lead && !$('#bp-production-hero .aud-hero-rating')) {
      const r = el('a', 'aud-hero-rating', '<b>★ 5,0</b> · 636 оценок на Яндексе');
      Object.assign(r, { href: REVIEWS, target: '_blank', rel: 'noopener' });
      lead.after(r);
    }
    for (const s of document.querySelectorAll('#bp-production-hero .bp-calm__booking-full, #bp-production-hero .bp-calm__booking-short')) s.textContent = 'Цены на мои даты';
    const awards = $('#bp-production-hero .bp-calm__awards');
    if (awards && !awards.dataset.audit) {
      awards.dataset.audit = '1';
      const top30 = awards.querySelector('.bp-hero__top30')?.closest('.bp-hero__medal');
      const rating = el('a', 'bp-hero__medal aud-rating', '<strong>★ 5,0</strong><small>636 оценок на Яндексе</small>');
      Object.assign(rating, { href: REVIEWS, target: '_blank', rel: 'noopener' });
      awards.prepend(rating);
      const cancel = el('span', 'bp-hero__medal aud-cancel', '<strong>Отмена</strong><small>бесплатно за 7 дней</small>');
      const split = [...awards.querySelectorAll('.bp-hero__medal')].find(m => /split/.test(m.getAttribute('href') || ''));
      (split || awards.lastElementChild).before(cancel);
      if (top30) { top30.classList.add('aud-top30'); awards.append(top30); }
    }
  }

  function header() {
    // Owner 08.12: the New Year button stays in the header (the only place New Year is mentioned).
    for (const t of document.querySelectorAll('#rec1185050691 .tn-atom__button-text, #rec1185050691 .tn-atom')) {
      const s = norm(t.textContent).toUpperCase();
      if (t.children.length) continue;
      if (s === 'ПРОВЕРИТЬ ДАТЫ И ЗАБРОНИРОВАТЬ') t.textContent = 'Цены на мои даты';
    }
    const book = $('#rec1185050691 .demo-ny-mobile-book');
    if (book && book.textContent !== 'Цены на мои даты') book.textContent = 'Цены на мои даты';
    document.documentElement.classList.add('aud-header');
  }

  // Season cards right under the first screen (owner 08.12): cosy breakfasts · winter fun with the slide. No New Year card (sold out), no tub card.
  function offers() {
    const wrap = $('#bp-winter-offers');
    if (!wrap || wrap.dataset.audit) return null;
    wrap.dataset.audit = '1';
    const ny = $('#bo-new-year'), warm = $('#bo-warming-weekdays'), fun = $('#tulupy');
    let food = null;
    if (warm) {
      food = warm.cloneNode(true);
      food.id = 'aud-breakfast';
      food.querySelector('.bo-t').textContent = 'Уютные завтраки';
      const d = food.querySelectorAll('.bo-d');
      if (d[0]) d[0].innerHTML = 'Просыпайтесь без спешки, любуйтесь зимним лесом — а завтрак мы доставим прямо в домик!<br><br>До 31 декабря завтрак на двоих включён в стоимость проживания<sup>*</sup> для всех гостей — и в будни, и в выходные.';
      if (d[1]) d[1].remove();
      const pic = food.querySelector('.bo-pic');
      if (pic) { const u = A + 'bp-winter-house-retouch-20261124/photo-047.webp'; pic.dataset.boImg = u; pic.style.backgroundImage = `url("${u}")`; pic.style.backgroundPosition = '50% 72%'; pic.setAttribute('aria-label', 'Завтрак на подносе в доме «Барских полей», за окном зимний лес'); }
      const b = food.querySelector('.bo-btn'); if (b) b.textContent = 'Цены на мои даты';
      // Valeria 08.12 20:33
      food.querySelector('.bo-actions')?.insertAdjacentHTML('beforeend', '<p class="bo-terms"><em>* Действует на новые бронирования с 09.12.26.</em></p>');
    }
    const grid = wrap.querySelector('.bo-grid');
    // Owner 08.12: the tub card is off; breakfasts · winter fun (centre) · New Year holidays in place of the tub card (20:05).
    if (warm) warm.classList.add('aud-hidden');
    if (grid) { [food, fun].filter(Boolean).forEach(c => grid.append(c)); grid.classList.add('aud-two'); }
    for (const b of wrap.querySelectorAll('.bo-btn')) if (/Выбрать даты/.test(b.textContent)) b.textContent = 'Цены на мои даты';
    const rec = wrap.closest('.t-rec');
    // Owner 08.12 22:20: only the holidays card goes below the houses; breakfasts and winter fun stay under the first screen.
    let hol = null;
    if (rec && ny) {
      hol = rec.cloneNode(true);
      hol.id = 'aud-holidays';
      for (const c of hol.querySelectorAll('.bo-card:not(#bo-new-year)')) c.remove();
      hol.querySelector('.bo-grid')?.classList.add('aud-one');
      for (const pic of hol.querySelectorAll('[data-bo-img]')) pic.style.backgroundImage = `url("${pic.dataset.boImg}")`;
      ny.remove();
    }
    offers.holidays = hol;
    return rec;
  }

  function scenarios() {
    if ($('#aud-scenarios')) return null;
    const tiles = [
      ['Вдвоём', 'Уютный Ривер для двоих', 'Свой дом без соседей за стеной, вечер у чана под звёздами, романтическое оформление по желанию.', `от&nbsp;<b>${rub(PRICES.river1[0])}</b> за&nbsp;ночь в&nbsp;будни`, 'https://barskie-polya.ru/rivers', A + 'storis/bp-svidanie.webp'],
      ['С детьми', 'Семьёй в лесу', 'Кроватка и стульчик для малыша бесплатно, детская площадка, игровая, горка, каток и ватрушки.', 'дома до&nbsp;6&nbsp;гостей', 'https://barskie-polya.ru/programmy/deti', W + 'dosug-tubing.webp'],
      ['Компанией', 'Друзья, до 6 человек', 'Шале, Барнхаусы и Барский дом: огороженный двор, своя баня или сауна, большая кухня-гостиная.', `от&nbsp;<b>${rub(PRICES.barnhause1[0])}</b> за&nbsp;ночь в&nbsp;будни`, 'https://barskie-polya.ru/barnhauses', W + 'folk-winter-company.webp'],
      ['Праздник', 'День рождения в доме', 'Украсим дом к заезду, подготовим праздничную программу. Веранда для гостей.', 'программа «День рождения»', 'https://barskie-polya.ru/programmy/birthday', A + 'storis/bp-dr.webp']
    ];
    const s = el('section', 'aud-scen');
    s.id = 'aud-scenarios';
    s.innerHTML = '<h2 class="aud-h2">Как хотите отдохнуть?</h2><div class="aud-scen__grid">' + tiles.map(([k, t, d, p, href, img]) =>
      `<a class="aud-scen__tile" href="${href}"><img src="${img}" alt="" loading="lazy" decoding="async"><span class="aud-scen__body"><span class="aud-scen__k">${k}</span><span class="aud-scen__t">${t}</span><span class="aud-scen__d">${d}</span><span class="aud-scen__p">${p}</span></span></a>`).join('') + '</div>';
    return s;
  }

  function included() {
    if ($('#aud-included')) return null;
    const s = el('section', 'aud-inc');
    s.id = 'aud-included';
    s.innerHTML = `<h2 class="aud-h2">Что входит в цену, а что по желанию</h2>
      <div class="aud-inc__grid">
        <div class="aud-inc__col"><h3>Уже в стоимости дома</h3><ul>
          <li><b>До 31 декабря — завтрак на двоих</b>, для всех гостей</li>
          <li>Мангальная зона у дома, шампуры</li>
          <li>Кухня с посудой — можно готовить самим</li>
          <li>Бельё, полотенца, гель для душа, фен</li>
          <li>Wi‑Fi, ТВ с Кинопоиском</li>
          <li>Валенки в каждом доме, тулупы и самовар по запросу</li>
          <li>Кроватка-манеж и стульчик для малыша</li>
          <li>Детская площадка, игровая комната, горка и каток</li>
          <li>Народные костюмы для фотосессии</li>
        </ul></div>
        <div class="aud-inc__col aud-inc__col--extra"><h3>По желанию, за доплату</h3><ul>
          <li>Банный чан у дома — от ${rub(5500)}, с наполнением — от ${rub(6500)}.</li>
          <li>Баня или сауна у дома — от ${rub(6000)} за 4 часа (Шале с купелью — ${rub(7000)})</li>
          <li>Обед и ужин с доставкой к дому, меню по QR-коду</li>
          <li>Программы «Свидание года», «Полная перезагрузка», оформление дома</li>
        </ul>
        <p class="aud-inc__note">Бесплатная отмена и перенос дат — не позднее чем за 7 дней до заезда.</p></div>
      </div>`;
    return s;
  }

  function pick() {
    if ($('#aud-pick')) return null;
    const s = el('section', 'aud-pick');
    s.id = 'aud-pick';
    s.innerHTML = `<div class="aud-pick__card">
      <h2 class="aud-h2">Подберём дом и посчитаем цену за 5 минут</h2>
      <p class="aud-lead">Напишите даты и сколько вас — пришлём 2–3 свободных дома с ценой. Отвечаем с 9:00 до 24:00.</p>
      <div class="aud-pick__actions">
        <a class="aud-btn aud-btn--main" href="#zayavka">Подобрать дом</a>
        <a class="aud-btn" href="${TG}" target="_blank" rel="noopener">Написать в Telegram</a>
        <a class="aud-btn" href="tel:${PHONE}">${PHONE_TXT}</a>
      </div></div>`;
    return s;
  }

  function texts() {
    // One wording about the tub everywhere: it is at every house, but paid separately.
    for (const li of document.querySelectorAll('#bp-life li, #rec5032523301 li, #rec5032523301 p')) {
      if (/оснащ[её]н банным чаном/i.test(li.textContent) && !li.dataset.audit) {
        li.dataset.audit = '1';
        li.innerHTML = `У каждого дома свой банный чан — подготовка по желанию, от ${rub(5500)}. В Гарден 1, Гарден 4, Барском доме и Шале есть собственная баня или сауна.`;
      }
    }
  }

  function bookingButtons() {
    // «К бронированию» → «Забронировать · от N ₽» when the calendar already knows the price for the period.
    for (const box of document.querySelectorAll('#bb-stay .bpc-calendar')) {
      const strong = [...box.querySelectorAll('strong')].find(s => /₽/.test(s.textContent) && /за весь период/.test(s.parentElement?.textContent || ''));
      const btn = [...box.querySelectorAll('a,button')].find(b => /К бронированию/.test(b.textContent));
      const t = `Забронировать · от ${norm(strong?.textContent)}`;
      if (strong && btn && btn.textContent !== t) btn.textContent = t;
    }
    for (const b of document.querySelectorAll('#bb-stay a, #bb-stay button')) {
      if (b.children.length === 0 && norm(b.textContent) === 'Даты и цены') b.textContent = 'Цены на мои даты';
    }
  }

  // Same changes the demo build makes in the HTML; on Tilda they run from the T123 at the bottom of the page, before the first screen is shown.
  function staticPatches() {
    const heroRec = $('#bp-production-hero');
    if (heroRec) {
      for (const sp of heroRec.querySelectorAll('.bp-calm__booking-full,.bp-calm__booking-short')) if (sp.textContent !== 'Цены на мои даты') sp.textContent = 'Цены на мои даты';
      const aw = heroRec.querySelector('.bp-calm__awards');
      if (aw && !aw.dataset.audit) {
        aw.dataset.audit = '1';
        aw.querySelector('.bp-hero__top30')?.closest('.bp-hero__medal')?.remove();
        if (!aw.querySelector('.aud-rating')) {
          const r = el('a', 'bp-hero__medal aud-rating', '<strong>★ 5,0</strong><small>636 оценок на Яндексе</small>');
          Object.assign(r, { href: REVIEWS, target: '_blank', rel: 'noopener' });
          aw.prepend(r);
        }
        const split = aw.querySelector('a[href*="/split"]');
        if (split && !aw.querySelector('.aud-cancel')) split.before(el('span', 'bp-hero__medal aud-cancel', '<strong>Отмена</strong><small>бесплатно за 7 дней</small>'));
      }
      const good = heroRec.querySelector('.bp-calm__awards [aria-label^="Хорошее место"]');
      if (good) {
        good.classList.add('aud-good');
        good.setAttribute('aria-label', 'Хорошее место Яндекса 2024, 2025 и 2026');
        const sm = good.querySelector('small'); if (sm) sm.textContent = '2024 · 2025 · 2026';
      }
    }
    const ny = $('#bo-new-year');
    if (ny && !ny.dataset.audit) {
      ny.dataset.audit = '1';
      const t = ny.querySelector('.bo-t'); if (t) t.textContent = 'Новогодние каникулы';
      const d = ny.querySelector('.bo-d'); if (d) d.textContent = 'Продлите новогоднюю сказку всей семьёй! Снежные прогулки, лесная горка и уютные вечера в домике — проведите январские каникулы с праздничным настроением с 3 по 11 января. 🎄';
      ny.querySelector('.bo-availability')?.remove();
      const act = ny.querySelector('.bo-actions');
      if (act) act.innerHTML = '<a class="bo-btn" href="https://barskie-polya.ru/booking?dfrom=2027-01-05&amp;dto=2027-01-07&amp;adults=2&amp;scroll_to_rooms=1">Свободные дома</a><div class="aud-ny-wait"><span>Новый год забронирован</span><a class="aud-btn-ghost bo-btn" href="' + TG + '" target="_blank" rel="noopener">В лист ожидания</a></div>';
    }
    // «Досуг»: without the two décor photos (owner video 08.12)
    const g = [...document.querySelectorAll('.bp-media__slide img[alt^="Досуг в Барских полях — фото 1"]')].filter(i => /фото 1[01]$/.test(i.alt));
    if (g.length) {
      const box = g[0].closest('.bp-media');
      g.forEach(i => i.closest('.bp-media__slide').remove());
      const c = box?.querySelector('.bp-media__counter'); if (c) c.textContent = '1 / ' + box.querySelectorAll('.bp-media__slide').length;
    }
  }

  function run() {
    staticPatches(); hero(); header(); texts();
    if (document.documentElement.classList.contains('aud-on')) return;
    const heroRec = $('#rec5032272401'), stripRec = $('#rec684880488');
    if (!heroRec || !stripRec) return;
    // Order: first screen → breakfasts & winter fun → dates and houses → January holidays card (owner 08.12) →
    // «Как хотите отдохнуть?» → what is included → baths & programs → map → about → «Подберём» → reviews → contacts/FAQ.
    const offersRec = offers();
    if (offersRec) heroRec.after(offersRec);
    const tiles = scenarios(), inc = included();
    stripRec.after(...[offers.holidays, tiles, inc].filter(Boolean));
    const form = $('#rec1249647481'), p = pick();
    // Owner video 08.12 (2:46–3:00): «Подберём дом» goes up, right before «О базе отдыха».
    const about = $('#rec1185039396');
    if (p) { if (about) about.before(p); else if (form) form.after(p); }
    if (form) form.classList.add('aud-hidden');
    // Owner 08.12: guest reviews go right before the contacts.
    const reviews = ['rec1185039536', 'rec1185039546', 'rec1185039551'].map(id => document.getElementById(id)).filter(Boolean);
    if (form && reviews.length) form.after(...reviews);
    // Duplicates (audit p.12): «Здесь отдых становится особенным» carousel.
    for (const id of ['rec1534422731', 'rec1563205811']) document.getElementById(id)?.classList.add('aud-hidden');
    // Running ribbon → «Как хотите отдохнуть?» tiles (audit p.9, p.12).
    $('#bb-poloska')?.classList.add('aud-hidden');
    document.documentElement.classList.add('aud-on');
  }

  const start = () => setTimeout(run, 0);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start, { once: true }); else start();
  window.addEventListener('load', () => { run(); setTimeout(run, 1500); setTimeout(run, 4000); });
  new MutationObserver(() => bookingButtons()).observe(document.documentElement, { childList: true, subtree: true });
})();
