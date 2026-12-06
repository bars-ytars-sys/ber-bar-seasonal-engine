"""Expand only the current /new-year house selector to all 22 catalogue homes.

Pure/idempotent HTML transform. No fetching, booking lookup, or external writes.
Source facts: current ab8c3e5 br-catalog.html window.BRStayData.houses; current
new-year.html supplies the original 9 photographs, category copy, and booking
date query. The original selector was a 9-item representative array, not a
catalogue filter: one image per category, with no A-frame entry.

Integration: call enhance_newyear(t) for https://ecobr.ru/new-year immediately
before writing the source mirror. release2-text.py must still run LAST (B/N).
"""

from html import escape, unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


HERE = Path(__file__).resolve().parent
ASSET_ROOT = (
    "https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/"
    "prevyu/lid/december-offers-20261203"
)
MARKER = "<!-- BR-NEWYEAR-HOUSE-CATEGORIES:A:20261206 -->"
CATEGORIES = (
    ("bariloche", "Барилоче", ("bariloche",)),
    ("scandi", "Сканди", ("scandi",)),
    ("panorama", "Панорама", ("panorama",)),
    ("baus", "Баус", ("baus-1", "baus-2", "baus-3")),
    ("chalet", "Шале", ("chalet",)),
    ("house", "Хаус", tuple(f"house-{i}" for i in range(1, 5))),
    ("barn", "Барнхаус", tuple(f"barn-{i}" for i in range(1, 5))),
    ("sfera", "Сфера", ("sfera",)),
    ("holidayhouse", "Холидей Хаус", ("holidayhouse",)),
    ("aframe", "А-фрейм", ("aframe-black", "aframe-white", "aframe-neo", "aframe-luxe-black", "aframe-luxe-white")),
)


class _Span(HTMLParser):
    """Find one matching element while preserving every original source byte."""

    def __init__(self, source, tag, predicate):
        super().__init__(convert_charrefs=False)
        self.source, self.tag, self.predicate = source, tag, predicate
        self.lines = [0] + [m.end() for m in re.finditer("\n", source)]
        self.depth, self.start, self.result = 0, None, None
        self.feed(source)

    def source_position(self):
        row, column = self.getpos()
        return self.lines[row - 1] + column

    def handle_starttag(self, tag, attrs):
        if self.result is not None or tag != self.tag:
            return
        if self.depth:
            self.depth += 1
        elif self.predicate(dict(attrs)):
            self.start, self.depth = self.source_position(), 1

    def handle_endtag(self, tag):
        if self.result is not None or tag != self.tag or not self.depth:
            return
        self.depth -= 1
        if not self.depth:
            end = self.source.index(">", self.source_position()) + 1
            self.result = self.start, end


def _span(source, tag, predicate):
    result = _Span(source, tag, predicate).result
    if result is None:
        raise ValueError(f"Expected house selector {tag}")
    return result


def _booking(url, room):
    parts = urlsplit(url)
    query = [(key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True) if key != "onlyrooms"]
    query.append(("onlyrooms", str(room)))
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))


def _card(house, booking, description, original_image, first=False):
    name = escape(house["name"])
    capacity = f'до {house["capacity"]} гостей'
    image = original_image or house["image"]
    heading_id = ' id="дом-имя"' if first else ""
    capacity_id = ' id="дом-гости"' if first else ""
    copy_id = ' id="дом-текст"' if first else ""
    return (
        f'<article class="br-newyear-house" data-br-newyear-house="{house["id"]}">'
        f'<div class="выбор__заг"><h2 class="выбор__имя"{heading_id}>{name}</h2>'
        f'<span class="выбор__гости"{capacity_id}>{capacity}</span></div>'
        f'<p class="выбор__текст"{copy_id}>{escape(description)}</p>'
        f'<a class="выбор__фото br-newyear-house__photo" href="{escape(house["url"], quote=True)}" aria-label="Фото и описание: {name}">'
        f'<img src="{escape(image, quote=True)}" alt="{name} — зимний фасад" width="900" height="600"'
        + ('' if first else ' loading="lazy"') + ' decoding="async"></a>'
        '<div class="br-newyear-house__actions">'
        f'<a href="{escape(house["url"], quote=True)}">Фото и описание</a>'
        f'<a href="{escape(_booking(booking, house["roomId"]), quote=True)}">Проверить даты</a>'
        '</div></article>'
    )


def enhance_newyear(html: str) -> str:
    if MARKER in html:
        return html
    section_start, section_end = _span(html, "section", lambda a: a.get("id") == "дома")
    original_section = html[section_start:section_end]
    card_start, card_end = _span(original_section, "div", lambda a: "выбор__карточка" in a.get("class", "").split())
    tabs_start, tabs_end = _span(original_section, "div", lambda a: "выбор__вкладки" in a.get("class", "").split())
    legacy = re.search(
        r'/\* Вкладки домов: имя, вместимость, описание и фото\. \*/\s*'
        r'\(function \(\) \{[\s\S]*?\}\)\(\);', html
    )
    if legacy is None:
        raise ValueError("The legacy 9-category selector changed; re-audit it")
    raw_data = re.search(r'var данные = (\[\[.*?\]\]), фото =', legacy.group(0))
    if raw_data is None:
        raise ValueError("Expected the old nine representative entries")
    descriptions = json.loads(raw_data.group(1))
    if [row[0] for row in descriptions] != [row[1] for row in CATEGORIES[:9]]:
        raise ValueError("Original house categories changed")

    photos = re.findall(r'<img\b[^>]*\bsrc="([^"]+)"[^>]*>', original_section[card_start:card_end])
    if len(photos) != 9:
        raise ValueError("Expected all nine existing winter photographs")
    # Keep every existing representative photograph exactly; add other members
    # using the catalogue's current winter pictures, with no booking data fetch.
    representatives = ("bariloche", "scandi", "panorama", "baus-1", "chalet", "house-2", "barn-2", "sfera", "holidayhouse")
    original_images = dict(zip(representatives, map(unescape, photos)))
    booking_match = re.search(r'<a\b[^>]*\bclass="кнопка"[^>]*\bhref="([^"]+)"', original_section)
    if booking_match is None:
        raise ValueError("Expected the native New Year booking date link")
    booking = unescape(booking_match.group(1))
    data = json.loads(HERE.joinpath("newyear-house-categories-data.json").read_text())
    houses = {house["id"]: house for house in data["houses"]}
    expected_ids = [house for _, _, members in CATEGORIES for house in members]
    if len(expected_ids) != 22 or set(expected_ids) != set(houses):
        raise ValueError("Catalogue must contain exactly the 22 current houses")

    panels = []
    for index, (category, label, members) in enumerate(CATEGORIES):
        multiple = len(members) > 1
        css = " br-newyear-houses__panel--multiple" if multiple else ""
        hidden = " hidden" if index else ""
        # Existing category descriptions stay with their original categories.
        # For newly listed members, use the catalogue's existing factual detail.
        cards = "".join(_card(
            houses[house_id], booking,
            descriptions[index][2] if not multiple and index < 9 else houses[house_id]["detail"],
            original_images.get(house_id), index == 0,
        ) for house_id in members)
        intro = (f'<p class="выбор__текст br-newyear-houses__intro">{escape(descriptions[index][2])}</p>'
                 if multiple and index < 9 else "")
        panels.append(
            f'<div class="br-newyear-houses__panel{css}" data-br-newyear-category="{category}"'
            f' id="br-newyear-houses-{category}" role="tabpanel" aria-labelledby="br-newyear-tab-{category}"{hidden}>'
            + intro + '<div class="br-newyear-houses__grid">' + cards + '</div></div>'
        )
    panel_html = (
        MARKER + '<div class="выбор__карточка" aria-live="polite" data-br-newyear-houses="20261206">'
        + "".join(panels) + '</div>'
    )

    original_tabs = original_section[tabs_start:tabs_end]
    old_buttons = re.findall(r'<button\b[^>]*>[\s\S]*?</button>', original_tabs)
    if len(old_buttons) != 9:
        raise ValueError("Expected nine category buttons")
    tabs = []
    for index, (category, label, _) in enumerate(CATEGORIES):
        button = old_buttons[index] if index < 9 else (
            '<button type="button" class="вкладка" role="tab" aria-selected="false" data-i="9">А-фрейм</button>'
        )
        attrs = (f' id="br-newyear-tab-{category}" data-br-newyear-tab="{category}"'
                 f' aria-controls="br-newyear-houses-{category}" tabindex="{0 if index == 0 else -1}"')
        tabs.append(button.replace('<button', '<button' + attrs, 1))
    new_tabs = original_tabs[:original_tabs.index('>') + 1] + "".join(tabs) + '</div>'
    section = original_section
    for start, end, replacement in sorted([(card_start, card_end, panel_html), (tabs_start, tabs_end, new_tabs)], reverse=True):
        section = section[:start] + replacement + section[end:]
    html = html[:section_start] + section + html[section_end:]
    # Remove just this obsolete IIFE; countdown, navigation, native form, and
    # header callbacks in the same inline script remain byte-for-byte intact.
    html = html.replace(legacy.group(0), "", 1)
    style = f'<link rel="stylesheet" href="{ASSET_ROOT}/br-newyear-houses.css?v=a-20261206">'
    script = f'<script src="{ASSET_ROOT}/br-newyear-houses.js?v=a-20261206" defer></script>'
    return html.replace('</head>', style + '</head>', 1).replace('</body>', script + '</body>', 1)
