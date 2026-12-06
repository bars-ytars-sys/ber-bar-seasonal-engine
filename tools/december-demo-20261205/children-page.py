"""Prepare /deti O/P without rewriting any unrelated Tilda records.

Integration: call enhance_children(html) only for the /deti BR source mirror,
after existing source-copy fixes and before writing the HTML. The function is
idempotent. Assets are siblings of the current demo root, not Tilda/Bnovo.

Birthday source: ea4f4fce39b66c0386e417728ba8e7b9db0c64dd,
prevyu/lid/br-winter-20261120/deti/index.html. The matching original generator
is local-redesign/br-winter-20261120/family_component.py (introduced d64c2e3,
reviewed in 8dee602, native typography and external CTA refined in ea4f4fc).
CSS/gallery behavior are the same historical component, scoped to this page.
Only the requested heading and button presentation of its existing contact
link differ from that source. Both original pictures are indoor party photos.
"""

from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
ASSET_ROOT = (
    "https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/"
    "prevyu/lid/december-offers-20261203"
)
MARKER = "<!-- BR-CHILDREN-PAGE:O-P:20261206 -->"


def _record_span(html: str, record: str) -> tuple[int, int]:
    entry = f'<div id="{record}"'
    if html.count(entry) != 1:
        raise ValueError(f"Expected exactly one {record}")
    start = html.index(entry)
    following = re.search(r'<div id="rec\d+"', html[start + len(entry):])
    if following is None:
        raise ValueError(f"Cannot locate end of {record}")
    return start, start + len(entry) + following.start()


def enhance_children(html: str) -> str:
    """Remove the repeated activity section and restore the old party block."""
    if MARKER in html:
        return html

    # O: retain the family house comparison, food, SPA, directions, and contacts.
    # The repeated four activities alone are removed from the later guide.
    duplicate = re.compile(
        r'<section class="bfg-section" aria-labelledby="bfg-activities-title">'
        r'[\s\S]*?</section>'
    )
    matches = list(duplicate.finditer(html))
    if len(matches) != 1:
        raise ValueError("Expected the single duplicated family activity section")
    original_duplicate = matches[0].group(0)
    useful = (
        "Планируйте прогулку по погоде и оставайтесь рядом с ребёнком.",
        "Следуйте правилам фермы и рекомендациям сотрудников.",
        "Время и возможность прогулки согласуйте заранее с учётом погоды.",
        "наличие уточните для выбранного дома.",
    )
    if not all(text in original_duplicate for text in useful):
        raise ValueError("The source recommendations changed; re-audit before transfer")
    html = duplicate.sub("", html, count=1)

    start, end = _record_span(html, "rec1750149901")
    record = html[start:end]
    native_end = re.search(r'(</div>\s*)$', record)
    if not native_end or "<!-- /T396 -->" not in record:
        raise ValueError("The native activity record structure changed")
    notes = HERE.joinpath("children-page-notes.html").read_text().strip()
    record = record[:native_end.start()] + notes + record[native_end.start():]
    html = html[:start] + record + html[end:]

    # P: the existing holiday component occupied this same location in ea4f4fc:
    # immediately after the first-screen block and before the activity heading.
    entry = '<div id="rec1750147771"'
    if html.count(entry) != 1 or 'id="detskiy-prazdnik"' in html:
        raise ValueError("Unexpected party or native heading structure")
    birthday = HERE.joinpath("children-page-birthday.html").read_text().strip()
    html = html.replace(entry, MARKER + birthday + entry, 1)

    style = f'<link rel="stylesheet" href="{ASSET_ROOT}/br-children-page.css?v=op-20261206">'
    script = f'<script src="{ASSET_ROOT}/br-children-page.js?v=op-20261206" defer></script>'
    if html.count("</head>") != 1 or html.count("</body>") != 1:
        raise ValueError("Expected one head and body")
    return html.replace("</head>", style + "</head>", 1).replace("</body>", script + "</body>", 1)
