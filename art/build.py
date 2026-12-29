"""Draws the profile images: python build.py  (needs pillow, fonttools, potracer, numpy)"""
import base64, io, re
from pathlib import Path
import numpy as np, potrace
from PIL import Image
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
HERE = Path(__file__).parent; S = HERE / 'src'; OUT = HERE.parent / 'profile' / 'img'
CREAM, GOLD, INK = '#fff3dc', '#ffcf33', '#141216'

def paths(f): return re.findall(r'<path[^>]*?\sd="([^"]+)"', (S / f).read_text(encoding='utf-8'))
def screen(f, x, y, w, shade):
    im = Image.open(S / f).convert('RGB'); h = w * im.height / im.width; im.thumbnail((1500, 1500), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=86, method=6); data = base64.b64encode(b.getvalue()).decode()
    return (f'<rect x="{x - 26}" y="{y + 26}" width="{w}" height="{h:.0f}" rx="20" fill="{shade}"/><clipPath id="s"><rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="20"/></clipPath>'
            f'<image x="{x}" y="{y}" width="{w}" height="{h:.0f}" clip-path="url(#s)" preserveAspectRatio="none" href="data:image/webp;base64,{data}"/>')
def save(name, h, bg, css, body):
    css += '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
    OUT.mkdir(parents=True, exist_ok=True); f = OUT / f'{name}.svg'
    f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 {h}"><style>{css}</style><clipPath id="c"><rect width="1600" height="{h}" rx="32"/></clipPath><g clip-path="url(#c)"><path fill="{bg}" d="M0 0h1600v{h}H0z"/>{body}</g></svg>', encoding='utf-8', newline='\n')
    print(name, f.stat().st_size // 1024, 'KB')

def lettering(text, x, base, width):
    f = TTFont(S / 'anybody-black.ttf'); cm, hm, gs = f.getBestCmap(), f['hmtx'], f.getGlyphSet(); k = width / sum(hm[cm[ord(c)]][0] for c in text); at, d = {}, ''
    for c in text: g = cm[ord(c)]; pen = SVGPathPen(gs, lambda v: f'{v:.1f}'); gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, base))); d += pen.getCommands(); at[c] = x; x += hm[g][0] * k
    return d, at
def crown():   # the hand-drawn crown of the TaxPhobia avatar, as an outline
    im = Image.open(S / 'crown.png').convert('RGBA'); a = np.asarray(im)[..., 3] > 128; ys, xs = np.where(a); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; h, w = a.shape; p = lambda q: f'{q.x / w * 100:.2f} {q.y / w * 100:.2f}'; d = ''
    for c in potrace.Bitmap(~np.pad(a, 2)).trace(turdsize=80, opttolerance=.6):
        d += 'M' + p(c.start_point) + ''.join(f'L{p(s.c)}L{p(s.end_point)}' if s.is_corner else f'C{p(s.c1)} {p(s.c2)} {p(s.end_point)}' for s in c.segments) + 'Z'
    return d, h / w * 100

def banner():
    d, at = lettering('TaxPhobia', 70, 570, 1460); c, ch = crown()
    save('banner', 640, '#7a2ff2', '.d{stroke-dasharray:100;animation:d 9s ease-in-out infinite}@keyframes d{0%{stroke-dashoffset:100}16%,94%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}',
         f'<path fill="{CREAM}" d="{d}"/><mask id="m" maskUnits="userSpaceOnUse" x="-20" y="-20" width="140" height="140"><path class="d" d="M13 {ch:.0f}L3 40L31 63L45 3L62 49L87 14L97 {ch - 12:.0f}L10 {ch - 2:.0f}" pathLength="100" fill="none" stroke="#fff" stroke-width="19" stroke-linejoin="round" stroke-linecap="round"/></mask>'
         f'<g transform="translate({at["h"] - 105:.0f} 22) scale(3.35)"><path mask="url(#m)" fill="{GOLD}" stroke="{GOLD}" stroke-width="1.6" stroke-linejoin="round" fill-rule="evenodd" d="{c}"/></g>')
def ritmo():
    bars = ''.join(f'<path class="b" style="animation-delay:{-i * .37}s" d="{d}"/>' for i, d in enumerate(paths('ritmo-icon.svg')[1:4]))
    save('ritmo', 640, '#ff5470', '.b{animation:b 2.2s ease-in-out infinite}@keyframes b{0%,100%{transform:translate(0,0)}50%{transform:translate(48px,-110px)}}',
         f'<g fill="{CREAM}" transform="translate(60 118) scale(.222)">{bars}</g>' + screen('ritmo.png', 560, 80, 1100, '#c92a49'))
def legio():
    parts = [p + 'Z' for p in paths('legio.svg')[0].split('Z') if p]; size = lambda p: np.ptp(np.array(re.findall(r'(-?[\d.]+) (-?[\d.]+)', p), float), 0).max(); crest = max(parts, key=size); rest = ''.join(p for p in parts if p is not crest)
    save('legio', 640, '#a3121f', '.h{transform-origin:640px 1000px;animation:h 6s ease-in-out infinite}@keyframes h{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(3deg)}}',
         screen('legio.png', 70, 80, 1040, '#6f0a14') + f'<g transform="translate(1010 -20) scale(.53)"><g class="h"><path fill="{GOLD}" d="{crest}"/><path fill="{CREAM}" fill-rule="evenodd" d="{rest}"/></g></g>')
def taxchess():
    k = paths('bN.svg')
    save('taxchess', 640, '#ffc62e', '.k{transform-origin:22px 39px;animation:k 4s infinite}@keyframes k{0%,56%,100%{transform:none}62%{transform:scale(1.05,.94)}74%{transform:translateY(-7px) rotate(-7deg)}86%{transform:scale(1.04,.95)}92%{transform:none}}.o{transform-origin:26px 40px;animation:o 4s infinite}@keyframes o{0%,62%,86%,100%{transform:none}74%{transform:scaleX(.72)}}',
         f'<g transform="translate(-22 48) scale(13)"><ellipse class="o" cx="26" cy="40" rx="14" ry="1.8" fill="#d99a06"/><g class="k" fill="{INK}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"><path d="{k[0]}"/><path d="{k[1]}"/><path fill="{CREAM}" stroke="{CREAM}" d="{k[2]}"/><path fill="{CREAM}" stroke="none" d="{k[3]}"/></g></g>' + screen('taxchess.png', 600, 80, 1060, '#d99a06'))
def requiem():
    d = paths('requiem-icon.svg')[1]
    rings = ''.join(f'<circle class="r" style="animation-delay:{-i * 1.5}s" cx="38" cy="49.5" r="10.75"/>' for i in range(4))
    save('requiem', 560, '#17161c', '.r{fill:none;stroke:#ff3b30;stroke-width:.5;transform-origin:38px 49.5px;animation:r 6s linear infinite}@keyframes r{0%{transform:scale(1);opacity:.9}100%{transform:scale(9);opacity:0}}',
         f'<g transform="translate(546 34) scale(7.6)">{rings}<path fill="{CREAM}" d="{d}"/><circle cx="38" cy="49.5" r="10.75" fill="#ff3b30"/></g>')
def sharkle():
    body = 'M400 318C540 200 760 128 960 140C1100 150 1196 212 1216 286C1204 356 1100 412 950 424C740 440 540 392 400 330Z'
    bub = ''.join(f'<circle class="u" style="animation-delay:{-d}s" cx="{x}" cy="600" r="{r}"/>' for x, r, d in ((1310, 20, 0), (1370, 11, 2.6), (1280, 9, 5), (230, 14, 3.6)))
    save('sharkle', 560, '#2f9be8', '.s{animation:s 5s ease-in-out infinite}@keyframes s{0%,100%{transform:translateY(-9px)}50%{transform:translateY(12px)}}.t{transform-origin:430px 322px;animation:t 1.6s ease-in-out infinite}@keyframes t{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.72)}}.u{fill:none;stroke:#fff;stroke-width:5;animation:u 7s linear infinite}@keyframes u{0%{transform:translateY(40px)}100%{transform:translateY(-660px)}}',
         f'<path fill="#2588d2" d="M0 420C260 350 480 470 780 430S1300 350 1600 430V560H0z"/>{bub}<g class="s"><g class="t"><path fill="#17426e" d="M450 322C400 268 330 190 262 138C268 214 296 278 322 318C298 366 280 424 280 486C348 452 412 384 450 336Z"/></g><path fill="#17426e" d="M640 200C650 120 630 66 590 30C710 40 830 96 880 170Z"/>'
         f'<clipPath id="b"><path d="{body}"/></clipPath><path fill="#1d5288" d="{body}"/><path clip-path="url(#b)" fill="{CREAM}" d="M380 350C640 372 800 330 960 330C1080 330 1150 318 1240 282V460H380z"/>'
         f'<path fill="#17426e" d="M850 352C830 440 760 508 668 530C672 460 700 396 742 350Z"/><circle cx="1096" cy="240" r="21" fill="{INK}"/><circle cx="1103" cy="232" r="7" fill="#fff"/><path fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" d="M1080 340C1116 350 1150 340 1172 316"/>'
         f'<path fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round" d="M948 262C940 210 944 164 962 128"/><circle cx="950" cy="284" r="72" fill="{GOLD}"/><circle cx="950" cy="284" r="54" fill="{INK}"/></g>')

for f in (banner, ritmo, legio, taxchess, requiem, sharkle): f()
