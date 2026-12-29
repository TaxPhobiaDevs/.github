"""Shared drawing helpers: text as vector paths, pixel sprites, card frame."""
import base64, io, json, math, random, re
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

SRC = Path(__file__).parent / 'src'
OUT = Path(__file__).parent.parent / 'profile' / 'img'

class Face:
    def __init__(s, file, axes):
        f = instantiateVariableFont(TTFont(file), axes)
        s.gs, s.cm, s.hm, s.upm, s.cache = f.getGlyphSet(), f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm, {}
    def width(s, t, size): return sum(s.hm[s.cm[ord(c)]][0] for c in t) * size / s.upm
    def path(s, t, x, y, size, fill='#f3ead6', extra='', anchor=0):
        k = size / s.upm; x -= s.width(t, size) * anchor; pos = 0; out = []
        for c in t:
            g = s.cm[ord(c)]; p = SVGPathPen(s.gs, ntos=lambda v: f'{v:.0f}')
            # Shift each glyph inside the pen so a whole string is one path.
            s.gs[g].draw(TransformPen(p, (1, 0, 0, 1, pos, 0))); out.append(p.getCommands()); pos += s.hm[g][0]
        return f'<path fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.4f} {-k:.4f})" {extra} d="{"".join(out)}"/>'
DISP = Face(SRC / 'anybody.woff2', {'wght': 900, 'wdth': 62})
ax = {a.axisTag: a.defaultValue for a in TTFont(SRC / 'dmsans.woff2')['fvar'].axes}
BODY = Face(SRC / 'dmsans.woff2', {**ax, 'wght': 450}); BOLD = Face(SRC / 'dmsans.woff2', {**ax, 'wght': 700})
CREAM, SOFT, JET, LINE, GOLD = '#f3ead6', '#d6cdba', '#101010', '#3c3c3c', '#e3bb2c'

def shot(file, crop, size, q=82):
    im = Image.open(SRC / file).convert('RGB').crop(crop).resize(size, Image.LANCZOS); b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def png(file, n):
    b = io.BytesIO(); Image.open(SRC / file).convert('RGBA').resize((n, n), Image.LANCZOS).save(b, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
def save(name, s):
    ET.fromstring(s)  # a broken file must fail here, not on the profile page
    (OUT / f'{name}.svg').write_text(s, encoding='utf-8', newline='\n'); print(f'{name:14}{len(s) // 1024:5} KB')
def rect(x, y, w, h, fill, r=0, extra=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"' + (f' rx="{r}"' if r else '') + f' {extra}/>'
def svg(name, W, H, label, css, body, seed, tx=(60, 740)):
    rnd = random.Random(seed)
    pts = [(rnd.randrange(W), rnd.randrange(H), z, c) for z, c in rnd.choices([(3, '#666'), (3, '#c9c1b0'), (6, '#8a8577')], k=44 * H // 720)]
    stars = ''.join(rect(x, y, z, z, c) for x, y, z, c in pts if not (tx[0] < x < tx[1] and y > 190) and not (H < 700 and x > 780))
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><style>{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<clipPath id="r"><rect width="{W}" height="{H}" rx="28"/></clipPath><pattern id="d" width="22" height="22" patternUnits="userSpaceOnUse"><path fill="#262626" d="M8 8h2v2H8z"/></pattern>
<g clip-path="url(#r)">{rect(0, 0, W, H, JET)}{rect(0, 0, W, H, 'url(#d)')}{stars}{body}</g>
<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="27" fill="none" stroke="{LINE}" stroke-width="3"/></svg>'''
    save(name, s)
def title(x, icon, name, l1, l2):
    return f'<g transform="translate({x} 92)">{icon}</g>' + DISP.path(name, x - 4, 358, 144) + BODY.path(l1, x, 446, 42, SOFT) + BODY.path(l2, x, 498, 42, SOFT)
def window(id, x, y, w, h, img, r=20):
    return f'<clipPath id="{id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath><image clip-path="url(#{id})" x="{x}" y="{y}" width="{w}" height="{h}" href="{img}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{LINE}" stroke-width="2"/>'
SHADOW = '<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="22" stdDeviation="22" flood-opacity=".75"/></filter>'


# ---- Pixel art
def ok(l, c, h):
    a, b = c * math.cos(math.radians(h)), c * math.sin(math.radians(h))
    L, M, S = ((l + x * a + y * b) ** 3 for x, y in ((.3963377774, .2158037573), (-.1055613458, -.0638541728), (-.0894841775, -1.291485548)))
    f = lambda v: round(255 * max(0, min(1, 12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055)))
    return '#%02x%02x%02x' % (f(4.0767416621*L - 3.3077115913*M + .2309699292*S), f(-1.2684380046*L + 2.6097574011*M - .3413193965*S), f(-.0041960863*L - .7034186147*M + 1.707614701*S))
class Grid(dict):
    def box(s, x, y, w, h, c):
        for i in range(x, x + w):
            for j in range(y, y + h): s[i, j] = c
    def art(s, x, y, rows, pal):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch in pal: s[x + i, y + j] = pal[ch]
        return s
    def out(s):
        by = defaultdict(list)
        for (x, y), c in sorted(s.items(), key=lambda t: (t[0][1], t[0][0])):
            r = by[c]
            if r and r[-1][1] == y and r[-1][0] + r[-1][2] == x: r[-1][2] += 1
            else: r.append([x, y, 1])
        return ''.join(f'<path fill="{c}" d="' + ''.join(f'M{x} {y}h{n}v1h-{n}z' for x, y, n in r) + '"/>' for c, r in by.items())
def art(rows, pal, x=0, y=0): return Grid().art(x, y, rows, pal).out()
mix = lambda a, b, t: '#%02x%02x%02x' % tuple(round(int(a[i:i+2], 16) * (1 - t) + int(b[i:i+2], 16) * t) for i in (1, 3, 5))

FRAMES = json.loads((SRC / 'sharkle.json').read_text())
SHARK = {'b': ok(.631, .085, 244), 'B': ok(.904, .026, 232), 'h': '#74747f', 'e': '#0d1526'}  # headphones lighter than on the website, to show on black
def sharkle(pal=SHARK):
    """Two swimming frames centred on 0,0; needs the .t/.t1 rules in SWIM."""
    return ''.join(f'<g class="t t{n}">{art(FRAMES[n], pal, -10, -4)}</g>' for n in (0, 1))
SWIM = '.t{animation:t .5s steps(1) infinite}.t1{opacity:0;animation-delay:-.25s}@keyframes t{0%{opacity:1}50%,100%{opacity:0}}'
MAN = ['.hhhh.', 'hhhhhh', 'hssss.', '.sese.', '.ssss.', 'cccccc', 'cccccc', 'sccccs', '.pppp.', '.pppp.', '.p..p.', '.k..k.']
def pixels(size, x, y, body, extra=''): return f'<g transform="translate({x} {y}) scale({size})" shape-rendering="crispEdges" {extra}>{body}</g>'
