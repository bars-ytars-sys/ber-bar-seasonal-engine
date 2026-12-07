"""House page booking buttons open Bnovo with that house preselected (BR demo)."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_DATA = (ROOT / 'prevyu/lid/br-stay-data.js').read_text().split('=', 1)[1].lstrip()
ROOMS = {h['id']: h['roomId'] for h in json.JSONDecoder().raw_decode(_DATA)[0]['houses']}
LINK = re.compile(r'(<a [^>]*href=")https://ecobr\.ru/booking("[^>]*>)(.*?)(</a>)', re.S)


def text(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html)).strip()


def house_booking(t, slug):
    """Point «ПРОВЕРИТЬ ДАТЫ» and the «здесь» link right after it to this house only."""
    if slug not in ROOMS:
        return t
    url = f'https://ecobr.ru/booking?onlyrooms={ROOMS[slug]}&amp;scroll_to_rooms=1'
    state = {'button': False, 'here': False}

    def swap(m):
        label = text(m.group(3))
        if not state['button'] and label == 'ПРОВЕРИТЬ ДАТЫ':
            state['button'] = True
        elif state['button'] and not state['here'] and label == 'здесь':
            state['here'] = True
        else:
            return m.group()
        return m.group(1) + url + m.group(2) + m.group(3) + m.group(4)

    out = LINK.sub(swap, t)
    assert state['button'] and state['here'], slug
    return out


if __name__ == '__main__':
    page = ('<a href="https://ecobr.ru/booking">ПРОВЕРИТЬ ДАТЫ И ЗАБРОНИРОВАТЬ</a>'
            '<a href="https://ecobr.ru/booking"><b>ПРОВЕРИТЬ ДАТЫ</b></a><a href="https://ecobr.ru/booking">здесь</a>'
            '<a href="https://ecobr.ru/booking">здесь</a>')
    out = house_booking(page, 'baus-1')
    assert out.count('onlyrooms=509613') == 2 and out.startswith('<a href="https://ecobr.ru/booking">П'), out
    assert len(ROOMS) == 22
    print('ok')
