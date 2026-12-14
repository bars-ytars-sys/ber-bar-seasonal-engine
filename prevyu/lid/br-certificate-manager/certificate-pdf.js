// PDF сертификата «Берёзовой рощи»: тот же вид, что карточка предпросмотра на странице заказа (бумага сверху, фото снизу), A4 вертикально.
const rubles = new Intl.NumberFormat('ru-RU');
const sans = 'TildaSans, Arial, sans-serif';
const title = 'DespairDisplay, TildaSans, Arial, sans-serif';
const ink = '#191c1b', muted = '#4c5d56', green = '#0c7659';

function cover(context, image, x, y, width, height) {
  const scale = Math.max(width / image.naturalWidth, height / image.naturalHeight);
  const w = width / scale, h = height / scale;
  context.drawImage(image, (image.naturalWidth - w) / 2, (image.naturalHeight - h) / 2, w, h, x, y, width, height);
}

function fit(context, text, size, weight, family, width) {
  context.font = weight + ' ' + size + 'px ' + family;
  const measured = context.measureText(text).width;
  if (measured > width) context.font = weight + ' ' + Math.floor(size * width / measured) + 'px ' + family;
}

function lines(context, text, width, max) {
  const out = [];
  for (const paragraph of text.split('\n')) {
    let line = '';
    for (const word of paragraph.split(/\s+/).filter(Boolean)) {
      const next = line ? line + ' ' + word : word;
      if (line && context.measureText(next).width > width) { out.push(line); line = word; } else line = next;
    }
    if (line) out.push(line);
  }
  return out.length > max ? null : out;
}

export function drawCertificate(sheet, photo, logo, {name, sender, overline, greeting, nominal, number}) {
  const c = sheet.getContext('2d', {alpha: false});
  c.setTransform(sheet.width / 848, 0, 0, sheet.height / 1200, 0, 0);
  c.textBaseline = 'alphabetic';
  c.fillStyle = '#fff';
  c.fillRect(0, 0, 848, 1200);
  c.fillStyle = '#2ed8a3';
  c.fillRect(0, 0, 848, 10);
  const left = 64, width = 720;

  c.drawImage(logo, left, 58, 260, 260 * logo.naturalHeight / logo.naturalWidth);
  c.font = '400 25px ' + sans; c.fillStyle = green; c.textAlign = 'right';
  c.fillText('На проживание', left + width, 118);
  c.textAlign = 'left';

  let y = 196;
  if (overline) { fit(c, overline, 25, 400, sans, width); c.fillStyle = muted; c.fillText(overline, left, y); }
  y += 72;
  c.fillStyle = ink;
  fit(c, 'ПОДАРОЧНЫЙ', 68, 700, title, width); c.fillText('ПОДАРОЧНЫЙ', left, y);
  c.fillText('СЕРТИФИКАТ', left, y + 70);
  y += 70;

  const names = [['Кому', name || 'Имя получателя'], sender && ['От кого', sender]].filter(Boolean);
  if (names.length) {
    y += 70;
    names.forEach(([label, value], i) => {
      const x = left + i * (width / 2 + 8), w = names.length > 1 ? width / 2 - 16 : width;
      c.font = '400 24px ' + sans; c.fillStyle = muted; c.fillText(label, x, y);
      fit(c, value, 31, 700, sans, w); c.fillStyle = ink; c.fillText(value, x, y + 42);
    });
    y += 42;
  }

  if (greeting) {
    let size = 25, text;
    do { c.font = '400 ' + size + 'px ' + sans; text = lines(c, greeting, width, 4); size -= 1; } while (!text && size > 15);
    text ||= lines(c, greeting, width, 99).slice(0, 4);
    c.fillStyle = ink;
    const step = size * 1.42;
    y += 30;
    text.forEach((line, i) => c.fillText(line, left, y + step + i * step));
    y += step * text.length;
  }

  y = Math.max(y + 36, 560);
  c.fillStyle = '#d6dfdc'; c.fillRect(left, y, width, 2);
  y += 26;
  c.fillStyle = '#def8ef';
  c.beginPath(); c.roundRect(left, y, 300, 112, 16); c.fill();
  c.font = '400 20px ' + sans; c.fillStyle = green; c.fillText('НОМИНАЛ', left + 26, y + 38);
  const amount = Number.isSafeInteger(nominal) && nominal > 0 ? rubles.format(nominal) + ' ₽' : '— ₽';
  fit(c, amount, 50, 500, sans, 250); c.fillStyle = ink; c.fillText(amount, left + 26, y + 92);
  c.font = '400 24px ' + sans; c.fillStyle = muted;
  c.fillText('Срок действия — 6 месяцев.', left + 336, y + 50);
  fit(c, '№ ' + (number || '—'), 22, 400, sans, width - 336); c.fillText('№ ' + (number || '—'), left + 336, y + 88);

  const top = y + 112 + 34;
  cover(c, photo, 0, top, 848, 1200 - top);
  sheet.setAttribute('aria-label', 'Сертификат. Кому: ' + (name || 'не указано') + '. Номинал: ' + amount + '. Номер: ' + (number || 'не указан') + '.');
}

export async function loadCertificateFonts() {
  await Promise.all([
    document.fonts.load('700 68px DespairDisplay', 'ПОДАРОЧНЫЙ СЕРТИФИКАТ').catch(() => []),
    document.fonts.load('400 24px TildaSans', 'Номинал 10 000 ₽ Кому').catch(() => []),
    document.fonts.load('700 31px TildaSans', 'Анна').catch(() => []),
  ]);
}
