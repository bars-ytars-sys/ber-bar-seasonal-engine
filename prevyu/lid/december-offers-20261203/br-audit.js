(() => {
  'use strict';
  // Audit demo (08.12): changes from the site audit, layered over the December home demo.
  const A = 'https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/prevyu/lid/br-winter-20261120/br-assets/';
  const REVIEWS = 'https://yandex.ru/maps/org/beryozovaya_roshcha/91160063546/reviews/';
  // Weekday prices per night: the same table the live site uses for its price labels.
  const PRICES = [
    [/ХОЛИДЕЙ/, 13200], [/НЕО|NEO/, 11000], [/А-ФРЕЙМ.*ЛЮКС|ЛЮКС.*А-ФРЕЙМ/, 14300], [/А-ФРЕЙМ/, 12100],
    [/БАРИЛОЧЕ/, 22000], [/ПАНОРАМА/, 18000], [/СКАНДИ/, 16500], [/ШАЛЕ/, 16500],
    [/БАРНХАУС/, 14300], [/БАУС/, 13200], [/СФЕРА/, 12100], [/ХАУС/, 11000]
  ];
  const price = name => {
    const n = (name || '').toUpperCase().replace(/A/g, 'А').replace(/\s+/g, ' ');
    return (PRICES.find(([re]) => re.test(n)) || [0, 0])[1];
  };
  const rub = n => String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' ₽';
  const R = {
    couple: '385866,385865,385863,385864,390169,509613,509614,580069,385875',
    family: '385867,385868,385869,385870,617543,438674',
    company: '385871,385873,385874,385872,615528,653512,629588'
  };
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; return e; };
  const $ = (s, r = document) => r.querySelector(s);

  function hero() {
    const h1 = $('#br-home-title');
    if (!h1 || h1.dataset.audit) return;
    h1.dataset.audit = '1';
    // The brand keywords stay inside the H1 as a small first line.
    h1.innerHTML = '<span class="aud-eyebrow">База отдыха «Берёзовая роща» · Подмосковье</span><span class="aud-h1">Свой дом в&nbsp;берёзовой роще, в&nbsp;40&nbsp;минутах от&nbsp;Москвы</span>';
    const sub = $('#br-home-start .brx__sub');
    if (sub) sub.innerHTML = '22 дизайнерских дома, SPA с&nbsp;бассейном, ресторан и&nbsp;ферма. В&nbsp;будни от&nbsp;11&nbsp;000&nbsp;₽ за&nbsp;ночь.';
    const cta = $('#br-home-start .brx__cta'); if (cta) cta.textContent = 'Цены на мои даты';
    const ghost = $('#br-home-start .brx__ghost'); if (ghost) ghost.textContent = 'Подобрать дом';
    const aside = $('#br-home-benefits');
    if (aside) aside.innerHTML = `<ul class="aud-trust">
      <li><a href="${REVIEWS}" target="_blank" rel="noopener"><b>★ 5,0</b> · больше 1&nbsp;400 оценок на&nbsp;Яндекс Картах</a></li>
      <li><a href="site/br/split.html">Предоплата 50% · можно частями через Сплит</a></li>
      <li><a href="https://yandex.ru/maps/org/beryozovaya_roshcha/91160063546/" target="_blank" rel="noopener">«Хорошее место» Яндекса 5 лет подряд</a></li>
    </ul>`;
  }

  function header() {
    for (const t of document.querySelectorAll('#rec1729326481 .tn-atom__button-text, #rec1729326481 .tn-atom')) {
      const s = t.textContent.replace(/\s+/g, ' ').trim().toUpperCase();
      if (s === 'НОВЫЙ ГОД') (t.closest('.t396__elem') || t).style.display = 'none';
      if (s === 'ПРОВЕРИТЬ ДАТЫ И ЗАБРОНИРОВАТЬ' && !t.children.length) t.textContent = 'ЦЕНЫ НА МОИ ДАТЫ';
    }
  }

  function booking() {
    const title = $('#br-home-booking-title');
    if (!title || $('.aud-booking-note')) return;
    title.after(el('p', 'aud-booking-note', 'В&nbsp;будни от&nbsp;11&nbsp;000&nbsp;₽ за&nbsp;ночь · предоплата 50%, можно частями'));
  }

  function scenarios() {
    const after = $('#br-home-booking');
    if (!after || $('#aud-scenarios')) return null;
    const tiles = [
      ['Вдвоём', 'Романтика на двоих', 'Баусы, А-фреймы и Сфера: панорамные окна, чан у дома по желанию, ужин в ресторане.', 12100, 'за ночь в будни', 'site/br/booking.html?onlyrooms=' + R.couple, 'media/br-romantic-horses-640.webp'],
      ['С детьми', 'Семьёй на выходные', 'Хаусы, Шале, Холидей хаус. Ферма с животными, SPA с бассейном, детям до 14 лет — 50%.', 11000, 'за ночь в будни', 'site/br/booking.html?onlyrooms=' + R.family, 'media/br-scen-family-800.webp'],
      ['Компанией', 'Друзья, 6–8 человек', 'Барнхаусы, Сканди, Барилоче, Панорама. Большой дом, где хватит места всем.', 14300, 'за ночь в будни', 'site/br/booking.html?onlyrooms=' + R.company, 'media/scen-company/v1-friends-fire-winter.webp?v=2'],
      ['Праздник', 'День рождения, девичник', 'Готовые пакеты «День рождения» и «Девичник». Подберём дом под число гостей.', 9000, 'пакет + проживание', 'site/br/vip-programmy.html', 'media/scen-company/party-toast-chan.webp?v=2']
    ];
    const s = el('section', 'aud-scen');
    s.id = 'aud-scenarios';
    s.innerHTML = '<h2 class="aud-h2">Как хотите отдохнуть?</h2><div class="aud-scen__grid">' + tiles.map(([k, t, d, p, u, href, img]) =>
      `<a class="aud-scen__tile" href="${href}"><img src="${img}" alt="" loading="lazy" decoding="async"><span class="aud-scen__body"><span class="aud-scen__k">${k}</span><span class="aud-scen__t">${t}</span><span class="aud-scen__d">${d}</span><span class="aud-scen__p"><b>от&nbsp;${rub(p)}</b> ${u}</span></span></a>`).join('') + '</div>';
    after.after(s);
    return s;
  }

  function houses() {
    for (const card of document.querySelectorAll('#br-home-houses .brh-house')) {
      if (card.querySelector('.aud-price')) continue;
      const name = card.querySelector('.brh-card__name');
      const p = price(name?.textContent);
      const hot = {'А-фрейм люкс белый':11000,'Баус-2':10000,'Хаус-3':9000,'А-фрейм люкс черный':9000,'Барнхаус-1':11000,'Барнхаус-2':11000}[name?.textContent.trim()];
      if (p) name.after(el('p', 'aud-price', hot ? `в&nbsp;будни <s>от&nbsp;${rub(p)}</s> от&nbsp;<b>${rub(hot)}</b> за&nbsp;ночь` : `в&nbsp;будни от&nbsp;<b>${rub(p)}</b> за&nbsp;ночь`));
      const btn = card.querySelector('.brh-house__button'); if (btn) btn.textContent = 'Цены на мои даты';
    }
  }

  function reviews(after) {
    if (!after || $('#aud-reviews')) return null;
    const s = el('section', 'aud-rev');
    s.id = 'aud-reviews';
    s.innerHTML = `<h2 class="aud-h2">5,0 на Яндекс Картах — больше 1&nbsp;400 оценок гостей</h2>
      <p class="aud-lead">Отзывы показываем с Яндекс Карт как есть, без правок.</p>
      <div class="aud-rev__frame"><iframe src="https://yandex.ru/maps-reviews-widget/91160063546?comments" title="Отзывы гостей на Яндекс Картах" loading="lazy"></iframe></div>`;
    after.after(s);
    return s;
  }

  function form(after) {
    // Tilda's zero-block form breaks between breakpoints once its texts change; a plain card leads to the working callback popup.
    if (!after || $('#aud-pick')) return;
    document.getElementById('rec2056178221')?.classList.add('aud-hidden');
    const s = el('section', 'aud-pick');
    s.id = 'aud-pick';
    s.innerHTML = `<div class="aud-pick__card">
      <h2 class="aud-h2">Не хотите выбирать из 22 домов? Подберём за вас</h2>
      <p class="aud-lead">Скажите, когда и сколько вас. Отдел бронирования работает с 9:00 до 24:00 и предложит свободные дома с ценами.</p>
      <div class="aud-pick__actions">
        <a class="aud-btn aud-btn--main" href="#zayavka" role="button" aria-haspopup="dialog">Подобрать дом</a>
        <a class="aud-btn" href="https://t.me/ecobazabr" target="_blank" rel="noopener">Написать в Telegram</a>
        <a class="aud-btn" href="tel:+74951202008">+7 (495) 120-20-08</a>
      </div></div>`;
    after.after(s);
  }

  function contacts() {
    const atoms = [...document.querySelectorAll('.t396__elem[data-elem-type="text"] .tn-atom')];
    const first = atoms.find(t => t.textContent.replace(/\s+/g, ' ').trim().toLowerCase() === 'ваше личное пространство');
    const second = atoms.find(t => t.textContent.replace(/\s+/g, ' ').trim().toLowerCase() === 'восстановления');
    if (first && second) { first.textContent = '40 минут от Москвы'; { const e = second.closest('.t396__elem'); e.classList.add('aud-hidden'); e.style.setProperty('display', 'none', 'important'); } }
  }

  function run() {
    hero(); header(); houses(); contacts();
    const layout = $('#br-home-layout');
    if (!layout) return;
    // Order as in br.html (owner 08.12): dates → offers → houses → New Year → activities → programs → map;
    // audit blocks in between: scenarios before houses, «Подберём» after the map, then Yandex reviews.
    const offers = $('#br-home-offers'), cards = $('[data-br-slot="rec3546311701"], #rec3546311701');
    const booking = $('#br-home-booking'), houseBlock = $('#br-home-houses');
    const ny = $('#br-home-newyear'), programs = $('#programmy-otdyha'), map = $('#br-home-map');
    const activities = layout.querySelector('#br-home-activities')?.closest('.brh-wide-bg');
    const seq = [offers, cards, houseBlock, scenarios(), ny, activities].filter(Boolean); // owner 08.12: houses, then scenarios, New Year under them
    if (booking) booking.after(...seq);
    // Owner 08.12: «Программы отдыха» removed; the territory map takes its place after the activities.
    programs?.classList.add('aud-hidden');
    if (map && activities) activities.after(map);
    form(map || activities);
    // Owner 08.12: Yandex Maps reviews right after «Подберём за вас», before «40 минут от Москвы».
    reviews($('#aud-pick') || map || activities);
    document.documentElement.classList.add('aud-on');
  }
  const later = () => setTimeout(run, 0); // after br-site-runtime has placed the blocks
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', later, { once: true }); else later();
  window.addEventListener('load', () => { header(); houses(); contacts(); });
})();
