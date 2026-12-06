"""Owner's BP menu labels; BR and all destinations stay untouched."""
import re


def enhance_bp_menu(source):
    # Inventory: one header button label per BP page, none in SEO fields.
    source = source.replace('ШАЛЕ - NEW', 'ШАЛЕ')
    if 'id="bp-river-menu-arrow"' not in source:
        style = '<style id="bp-river-menu-arrow">#rec1185050696 [data-elem-id="1753779156721"]{display:none!important}</style>'
        source = re.sub(r'(<head\b[^>]*>)', lambda m: m.group() + style, source, count=1, flags=re.I)
    return source
