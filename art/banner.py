"""The header: the crown drops onto the h of TaxPhobia while Sharkle swims behind it."""
import math, random
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image
import kit as K

W, H, SIZE, BASE, S = 1600, 640, 360, 574, 5
THEMES = {  # background, squares, dots, border, three star colours; the light one is the purple of the website
    'dark': ('#101010', '#4a2a80', '#262626', '#3c3c3c', '#666', '#c9c1b0', '#8a8577'),
    'light': ('#8f45ff', '#6a32c4', '#8038ec', '#8f45ff', '#b58aff', K.CREAM, '#d9c2ff')}
CSS = K.SWIM + '''
.sw{translate:250px 0;animation:sw 26s linear -4s infinite}@keyframes sw{from{translate:-120px 0}to{translate:1720px 0}}
.wb{animation:wb 3s steps(8) infinite alternate}@keyframes wb{from{translate:0 -10px}to{translate:0 14px}}
.c{animation:drop .7s cubic-bezier(.5,0,.9,.5) .1s backwards,hop .45s ease-out .8s}
.h{animation:dip .4s ease-out .78s}
.g{animation:tw 5s ease-in-out infinite}
.s{fill:#fffbe0;opacity:0;animation:sp 6s steps(1) infinite}
@keyframes drop{from{translate:0 -420px}}
@keyframes hop{35%{translate:0 -26px}70%{translate:0 0}85%{translate:0 -7px}}
@keyframes dip{25%{translate:0 12px}}
@keyframes tw{50%{opacity:.45}}
@keyframes sp{0%{opacity:1}7%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}'''

SHARK = {**K.SHARK, 'b': '#6fb0dd', 'h': '#8f8f9c'}
def build():
    rnd = random.Random(7); word = 'TaxPhobia'; x = (W - K.DISP.width(word, SIZE)) / 2; letters = ''
    for ch in word:
        p = K.DISP.path(ch, x, BASE, SIZE); letters += f'<g class="h">{p}</g>' if ch == 'h' else p
        if ch == 'h':
            b = BoundsPen(K.DISP.gs); K.DISP.gs[K.DISP.cm[ord('h')]].draw(b); k = SIZE / K.DISP.upm; stem, top = x + b.bounds[0] * k + 55, BASE - b.bounds[3] * k
        x += K.DISP.width(ch, SIZE)
    im = Image.open(K.SRC / 'crown.png').convert('RGBA'); x0, _, x1, y1 = im.getbbox(); g = K.Grid()
    for i in range(im.width):
        for j in range(im.height):
            c = im.getpixel((i, j))
            if c[3] > 8: g[i, j] = '#%02x%02x%02x' % c[:3] + ('' if c[3] > 250 else '%02x' % c[3])
    cx, cy = stem - (x0 + x1) / 2 * S, top + 6 - y1 * S
    blobs = [(130, 200, 330, 170), (1440, 330, 300, 190), (420, 330, 200, 90), (1130, 150, 180, 80)]; groups = [''] * 6
    for i in range(8, W, 22):
        for j in range(8, H, 22):
            v = max(1 - math.hypot((i - b[0]) / b[2], (j - b[1]) / b[3]) for b in blobs) - rnd.random() * .35
            if v > 0: z = round(min(14, 4 + v * 22)); groups[rnd.randrange(6)] += f'<rect x="{i - z // 2}" y="{j - z // 2}" width="{z}" height="{z}" opacity="{min(1, .4 + v):.2f}"/>'
    clouds = ''.join(f'<g class="g" style="animation-delay:-{n * .83:.2f}s">{q}</g>' for n, q in enumerate(groups))
    stars = [(rnd.randrange(W), rnd.randrange(H), *rnd.choice([(3, 0), (3, 1), (6, 2)])) for _ in range(45)]
    glints = ''.join(f'<path class="s" style="animation-delay:{d}s" transform="translate({cx + a * S:.0f} {cy + b * S:.0f})" d="M-3-9h6v6h6v6h-6v6h-6v-6h-6v-6h6z"/>' for a, b, d in [(6, 12, 2), (57, 22, 3.3), (45, 6, 4.6), (14, 38, 5.4)])
    for name, (bg, sq, dot, edge, *sc) in THEMES.items():
        st = ''.join(K.rect(a, b, z, z, sc[c]) for a, b, z, c in stars)
        K.save(f'banner-{name}', f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="TaxPhobia"><style>{CSS}</style>
<clipPath id="r"><rect width="{W}" height="{H}" rx="28"/></clipPath><pattern id="d" width="22" height="22" patternUnits="userSpaceOnUse"><path fill="{dot}" d="M8 8h2v2H8z"/></pattern>
<g clip-path="url(#r)">{K.rect(0, 0, W, H, bg)}{K.rect(0, 0, W, H, 'url(#d)')}{st}<g fill="{sq}">{clouds}</g><g class="sw"><g class="wb">{K.pixels(10, 0, 150, K.sharkle(SHARK))}</g></g>{letters}<g class="c">{K.pixels(S, round(cx), round(cy), g.out())}</g>{glints}</g>
<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="27" fill="none" stroke="{edge}" stroke-width="3"/></svg>''')
