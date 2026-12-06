"""Winter photos for house tooltips on the BR territory map (demo only)."""
import re

A = 'https://bars-ytars-sys.github.io/ber-bar-seasonal-engine/prevyu/lid/br-winter-20261120/br-assets/card-previews/'
W = A + 'winter-series/'
PHOTOS = {
    'Хаус-1': W + 'house-1.webp', 'Хаус-2': A + 'house-winter-house-2.webp', 'Хаус-3': W + 'house-3.webp',
    'Хаус-4': W + 'house-4.webp', 'А-фрейм White': W + 'aframe-white.webp', 'А-фрейм Black': W + 'aframe-black.webp',
    'А-фрейм LUXE White': W + 'aframe-luxe-white.webp', 'А-фрейм LUXE Black': W + 'aframe-luxe-black.webp',
    'А-фрейм НЕО': W + 'aframe-neo.webp', 'Барнхаус-1': W + 'barn-1.webp', 'Барнхаус-2': W + 'barn-2.webp',
    'Барнхаус-3': W + 'barn-3.webp', 'Барнхаус-4': W + 'barn-4.webp', 'Сфера': W + 'sfera.webp',
    'Шале': W + 'chalet.webp', 'Барилоче': A + 'house-winter-bariloche.webp', 'Сканди': W + 'scandi.webp',
    'Панорама': A + 'hero-panorama-garland.webp', 'Холидей хаус': W + 'holidayhouse.webp',
    'Баус-2': W + 'baus-2.webp', 'Баус-3': W + 'baus-3.webp', 'BAUS-1': W + 'baus-1.webp', 'Баус-1': W + 'baus-1.webp',
}
TIP = re.compile(r'(<img class="tn-atom__tip-img" data-tipimg-original=")([^"]+)("> <div class=.tn-atom__tip-text.>)(.*?)(</div>)', re.S)


def winter_map(t):
    def swap(m):
        name = re.sub(r'<[^>]+>', '', m.group(4)).strip()
        return m.group(1) + PHOTOS.get(name, m.group(2)) + m.group(3) + m.group(4) + m.group(5)
    return TIP.sub(swap, t)


if __name__ == '__main__':
    sample = '<img class="tn-atom__tip-img" data-tipimg-original="x.webp"> <div class=\'tn-atom__tip-text\'><span>Шале</span></div>'
    assert 'winter-series/chalet.webp' in winter_map(sample)
    assert winter_map(sample.replace('Шале', 'Ферма')) == sample.replace('Шале', 'Ферма')
    print('ok')
