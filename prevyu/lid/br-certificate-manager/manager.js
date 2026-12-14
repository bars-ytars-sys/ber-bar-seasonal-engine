import {photos, photoUrl} from '../br-winter-20261120/certificate/photos.js?v=4';
import {downloadCertificate, loadImage} from '../bp-certificate-order/certificate-pdf.js';
import {drawCertificate, loadCertificateFonts} from './certificate-pdf.js?v=1';

const get = (id) => document.getElementById(id);
const form = get('issue-certificate');
const download = get('download-pdf');
const photoSelect = get('certificate-photo');
const status = get('pdf-status');
const sheet = get('certificate-sheet');
const fields = ['recipient', 'sender', 'overline', 'greeting', 'certificate-number'];

const read = () => ({
  name: get('recipient').value.trim(), sender: get('sender').value.trim(), overline: get('overline').value.trim(),
  greeting: get('greeting').value.trim(), number: get('certificate-number').value.trim(),
  nominal: get('denomination').validity.valid ? get('denomination').valueAsNumber : NaN,
});

// Текст заявки со страницы заказа: «Номер заявки: …», «Номинал: 10 000 ₽», «Получатель: …», «Фото: …» и т. д.
export function parseRequest(text) {
  const value = (label) => text.match(new RegExp('^' + label + ':\\s*(.+)$', 'm'))?.[1].trim() || '';
  const nominal = Number(value('Номинал').replace(/\(.*\)/, '').replace(/[^\d]/g, ''));
  const photo = [...photos].find(([, title]) => title === value('Фото'))?.[0];
  return {number: value('Номер заявки'), name: value('Получатель'), sender: value('От кого'),
    overline: value('Строка над заголовком'), greeting: value('Поздравление'), nominal, photo};
}

async function initialize() {
  for (const [id, title] of photos) photoSelect.add(new Option(title, id));
  let [photo, logo] = await Promise.all([
    loadImage(photoUrl(photoSelect.value)), loadImage('../br-winter-20261120/br-assets/brand-logo.svg'), loadCertificateFonts(),
  ]);
  let request = 0;
  const draw = () => drawCertificate(sheet, photo, logo, read());
  async function choosePhoto() {
    const mine = ++request;
    download.disabled = true;
    status.textContent = 'Загружается фото…';
    try {
      const selected = await loadImage(photoUrl(photoSelect.value));
      if (mine !== request) return;
      photo = selected; draw(); status.textContent = '';
    } catch {
      if (mine === request) status.textContent = 'Фото не загрузилось. Выберите его ещё раз.';
    } finally { if (mine === request) download.disabled = false; }
  }
  draw();
  photoSelect.disabled = false;
  download.disabled = false;
  photoSelect.addEventListener('change', choosePhoto);

  get('request').addEventListener('input', (event) => {
    const r = parseRequest(event.target.value);
    const set = (id, v) => { if (v) get(id).value = v; };
    set('recipient', r.name); set('sender', r.sender); set('overline', r.overline); set('greeting', r.greeting); set('certificate-number', r.number);
    if (r.nominal) get('denomination').value = r.nominal;
    get('request-status').textContent = r.name || r.nominal ? 'Поля заполнены из заявки — проверьте их.' : 'Не нашёл в тексте данных заявки.';
    if (r.photo && r.photo !== photoSelect.value) { photoSelect.value = r.photo; choosePhoto(); } else draw();
  });

  form.addEventListener('input', (event) => {
    if (event.target === photoSelect || event.target.id === 'request') return;
    event.target.setCustomValidity('');
    draw();
  });

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (download.disabled) return;
    get('recipient').setCustomValidity(get('recipient').value.trim() ? '' : 'Введите имя получателя.');
    get('certificate-number').setCustomValidity(get('certificate-number').value.trim() ? '' : 'Введите номер сертификата.');
    if (!form.reportValidity()) return;
    draw();
    download.disabled = true; photoSelect.disabled = true;
    try {
      await downloadCertificate(sheet, 'berezovaya-roshcha-' + read().number.replace(/[^\p{L}\p{N}._-]+/gu, '-') + '.pdf');
      status.textContent = 'PDF готов.';
    } catch {
      status.textContent = 'Не удалось скачать PDF. Повторите попытку.';
    } finally { photoSelect.disabled = false; download.disabled = false; }
  });
}

initialize().catch(() => { status.textContent = 'Не удалось загрузить макет. Обновите страницу.'; });
