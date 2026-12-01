"""Add the shared, flowing preview menu; keep all page SEO and native blocks."""
from pathlib import Path
import hashlib,re

HERE=Path(__file__).resolve().parent
def apply(source,prefix):
    assets = (
        ('menu-layout.css', 'link', 'href', '</head>'),
        ('menu-layout-wide.css', 'link', 'href', '</head>'),
        ('menu-layout.js', 'script', 'src', '</body>'),
    )
    for name, tag, attr, close in assets:
        is_stylesheet = tag == 'link'
        pattern = rf'<{tag}\b[^>]*{attr}=["\'][^"\']*/{re.escape(name)}[^"\']*["\'][^>]*>'
        source = re.sub(pattern if is_stylesheet else pattern + '</script>', '', source)
        digest = hashlib.sha256((HERE / 'assets' / name).read_bytes()).hexdigest()[:10]
        url = f'{prefix}/br-assets/{name}?v={digest}'
        code = f'<link rel="stylesheet" href="{url}">' if is_stylesheet else f'<script src="{url}" defer></script>'
        assert close in source
        source = source.replace(close, code + close, 1)
    return source
