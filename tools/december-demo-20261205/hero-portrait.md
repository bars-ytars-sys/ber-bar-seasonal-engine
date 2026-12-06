# Вертикальный фон первого экрана БР

Инструмент: встроенный imagegen. Источник идентичности дома: `prevyu/lid/br-winter-20261120/br-assets/hero-panorama-garland.webp`.

Выбранный кадр сохранён в `prevyu/lid/december-offers-20261203/media/br-hero-portrait-20261205.webp` (910 × 1729, 238 240 байт). PNG также сохранён в рабочей папке `.codex-work/hero-portrait/br-hero-portrait-final.png`. WebP — только сжатая копия выбранного изображения, без изменения композиции.

6 декабря: для первого экрана используется уменьшенная копия того же кадра `media/br-hero-portrait-20261206.webp` (828 × 1573, WebP quality 74, 120 524 байта). Источник выбран в исходном `<picture>` до первой отрисовки, preload старого AVIF ограничен планшетами 640–960 px. JS больше не подменяет источник. До загрузки портрета — родной тёмно-зелёный фон; появление 180 мс, без анимации при reduced-motion. Геометрия hero и источники ПК сохранены.

Первый промпт:

> Edit the reference photograph into one tall portrait architectural photograph for a full-bleed mobile hero. Preserve the same real house identity: asymmetrical rising shed roof, dark stone facade with warm vertical wood, two upper trapezoid windows, glass lower facade, terrace, broad steps and right pergola. Change camera distance and framing so the entire house is visible. Preserve snowy winter, warm inviting windows and delicate golden roofline string lights. Natural sky above for existing text and snowy foreground below for buttons. One continuous edge-to-edge photograph. No graphic backgrounds, borders, blank bands, letterboxing, panels, collage, text, UI, logos or watermark. Do not invent extra floors, roofs, windows or stairs.

Финальный уточняющий промпт:

> Image 1 is the edit target, image 2 is the authoritative reference for the same real house. Keep the tall portrait photograph, house identity, exact architecture, warm winter light and photographic color treatment from image 1. Make one framing correction only: pull the camera back approximately 12–15 percent so the entire house, left porch, roof, terrace, bottom steps and complete right-hand pergola fit within the photo with at least 8–10 percent natural winter landscape on each side. All architecture must remain inside that horizontal safe area for a narrow mobile cover crop. Do not squeeze or stretch the building. Keep the house large in the middle-lower half, leave natural winter sky above for existing text and modest snowy foreground below for existing buttons. One continuous edge-to-edge real photograph in a tall 9:19 portrait composition. No graphic panels, borders, letterboxing, blank color bands, artificial padding, collage, text or UI. Do not add any architecture or change the reference house.

Кадр выбирается только до 639 px через `<picture><source media>`. Исходные полноэкранная компоновка, текст, кнопки, затемнение и шрифты первого экрана сохраняются; ПК использует прежний горизонтальный кадр.
