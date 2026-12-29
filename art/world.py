"""The closing scene: where the group started, by day and by night."""
import math, random, re
import kit as K
from kit import GOLD, MAN, SWIM, Grid, art, mix, sharkle
W, H, P = 200, 95, 8
GG = art(['.###..###', '#....#...', '#.##.#.##', '#..#.#..#', '.###..###'], {'#': '#101010'}, 98, 36)

THEMES = {
 'dark': dict(sky=['#0f0b24', '#1b1240', '#2c1b63', '#452a86', '#6a3f9e'], far='#2a1d57', mid='#1e1a45', grass='#2f7a4a', grass2='#25633d', leaf='#1f5a3a', leaf2='#2a6e48', trunk='#4a3226', dirt='#4b3329', dirt2='#3d2921', stone='#2f2f3a', stone2='#27272f', stone3='#383845', sand='#8d7a55', wood='#6b4a30', wood2='#5b3e28', roof='#3a2438', roof2='#4a2f47', glass='#ffd35c', water='#2a5fae', deep='#122a5c', shine='#7fb4ff', cloud='#4b3585', text='#f3ead6', sub='#d9cdf0', night=1),
 'light': dict(sky=['#5bb8f5', '#7cc8f8', '#9dd8fa', '#c2e7fb', '#e6f5f4'], far='#a3cfe0', mid='#7dbb9c', grass='#6cc04a', grass2='#58a63b', leaf='#3f9446', leaf2='#55ab52', trunk='#7a5236', dirt='#9a6b46', dirt2='#87592f', stone='#8f939c', stone2='#81858f', stone3='#a0a4ac', sand='#ecd9a0', wood='#b98652', wood2='#a87645', roof='#a4473f', roof2='#b95a4f', glass='#bfe9ff', water='#3f95e8', deep='#2166b8', shine='#d5efff', cloud='#ffffff', text='#101c3a', sub='#1d3158', night=0)}

def build(theme):
    t = THEMES[theme]; R = random.Random(4); N = t['night']; body = []
    # sky: five bands with a dithered seam
    g = Grid(); band = 13
    for y in range(66):
        b = min(4, y // band); g.box(0, y, W, 1, t['sky'][b])
        if b < 4 and y % band >= band - 3:
            for x in range(W):
                d = y % band - (band - 3)
                if (x + y) % 2 == 0 and (d == 2 or (d == 1 and x % 4 < 2) or (d == 0 and x % 8 == 0)): g[x, y] = t['sky'][b + 1]
    body.append(g.out())
    if N:
        for k in range(4):
            s = Grid()
            for _ in range(24):
                x, y = R.randrange(W), R.randrange(44); col = R.choice(['#ffffff', '#c9b8ff', '#ffe9a8'])
                if not (39 < x < 161 and 7 < y < 32) and not (160 < x < 193 and y < 30): s[x, y] = col
            body.append(f'<g class="tw" style="animation-delay:-{k * 1.1}s">{s.out()}</g>')
        body.append('<g class="shoot">' + ''.join(f'<rect x="{-n*2}" y="{n}" width="2" height="1" fill="#fff" opacity="{1 - n * .16:.2f}"/>' for n in range(6)) + '</g>')
    m = Grid(); mc = ('#f4eecb', '#d8cfa2') if N else ('#ffe27a', '#ffd04a')
    m.box(170, 7, 13, 13, mc[0])
    for a, b, w, h in ([(173, 10, 3, 3), (178, 14, 3, 2), (174, 16, 2, 2)] if N else [(172, 9, 9, 9)]): m.box(a, b, w, h, mc[1])
    body.append(f'<g class="halo" fill="{mc[0]}"><path opacity=".10" d="M166-1h21v4h4v21h-4v4h-21v-4h-4v-21h4z"/><path opacity=".16" d="M168 3h17v2h2v17h-2v2h-17v-2h-2v-17h2z"/></g>' + m.out())
    c = Grid()
    for x, y, s in [(6, 1, 1), (72, 2, 0), (118, 34, 1), (150, 1, 0), (52, 35, 0)]:
        w = 24 if s else 17; c.box(x, y + 2, w, 3, t['cloud']); c.box(x + 4, y, w - 11, 2, t['cloud'])
    co = c.out(); body.append(f'<g class="cl" opacity="{.55 if N else .9}">{co}<g transform="translate(200)">{co}</g></g>')
    # hills in four-pixel blocks
    g = Grid()
    for x in range(W):
        q = x // 4 * 4; h1 = 45 + round(5 * math.sin(q * .045 + 1) + 3 * math.sin(q * .11)); h2 = 53 + round(3 * math.sin(q * .07 + 3) + 2 * math.sin(q * .17))
        g.box(x, h1, 1, 22, t['far']); g.box(x, h2, 1, 14, t['mid'])
    body.append(g.out())
    # ground, with the lake cut out
    g = Grid(); LX, RX, S = 122, 188, 62
    top = lambda x: S - (2 if x < 44 else 0)
    bed = lambda x: 82 - round(16 * max(0, abs(x // 4 * 4 + 2 - 155) / 33 - .35) ** 1.3 * 1.6)
    for x in range(W):
        for y in range(top(x), H):
            if LX <= x < RX and y < bed(x): continue
            bx, by = x // 2, y // 2; r = random.Random(bx * 991 + by * 77).random(); d = y - top(x)
            lake = LX - 5 <= x < RX + 5 and (y < bed(min(RX - 1, max(LX, x))) + 3)
            if lake and not (d < 2 and not LX - 2 <= x < RX + 2): col = t['sand'] if r > .25 else mix(t['sand'], '#000000', .08)
            elif d < 2 or (d == 2 and x % 5 in (0, 1, 3)): col = t['grass'] if r > .35 else t['grass2']
            elif d < 10 + (x // 6 % 3): col = t['dirt'] if r > .4 else t['dirt2']
            else: col = t['stone'] if r > .45 else t['stone2'] if r > .15 else t['stone3']
            g[x, y] = col
    for x, y, col in [(20, 80, '#e3bb2c'), (52, 88, '#4fd6d0'), (108, 84, '#a56bff'), (92, 78, '#e3bb2c'), (170, 90, '#4fd6d0'), (6, 90, '#a56bff'), (193, 82, '#e3bb2c')]:
        for a, b in [(0, 0), (2, 0), (1, 1), (3, 2), (0, 3), (2, 3)]: g[x + a, y + b] = col
    # the crown is still down there
    g.box(66, 79, 19, 12, '#16131c'); g.box(64, 82, 23, 7, '#16131c')
    for x in range(64, 87):
        if x % 3: g[x, 91] = t['stone2']
    body.append(g.out())
    CR = ['..o...o...o..', '..g...g...g..', 'o.gg.ggg.gg.o', 'g.ggggggggg.g', 'ggggGggRggGgg', '.gGggggggGgg.', '.ddddddddddd.']
    body.append(art(CR, {'o': '#fff3a8', 'g': '#f0c02f', 'G': '#c9921c', 'R': '#e0483c', 'd': '#a8761a'}, 69, 83) + '<path class="gl" fill="#fffbe0" d="M72 81h1v1h1v1h-1v1h-1v-1h-1v-1h1z"/><path class="gl g2" fill="#fffbe0" d="M81 84h1v1h1v1h-1v1h-1v-1h-1v-1h1z"/>')
    # house
    g = Grid(); hx, hy = 13, 42; g.box(hx, hy, 24, 18, t['wood'])
    for y in range(hy, hy + 18, 3): g.box(hx, y, 24, 1, t['wood2'])
    for n in range(8): g.box(hx - 3 + n * 2, hy - n - 1, 30 - n * 4 if 30 - n * 4 > 0 else 1, 1, t['roof'] if n % 2 else t['roof2'])
    g.box(hx + 17, hy - 9, 3, 6, t['stone3']); g.box(hx + 4, hy + 8, 5, 10, t['roof']); g[hx + 8, hy + 13] = '#e3bb2c'
    g.box(hx + 13, hy + 6, 7, 6, t['wood2']); g.box(hx + 14, hy + 7, 2, 4, t['glass']); g.box(hx + 17, hy + 7, 2, 4, t['glass'])
    body.append(''.join(f'<rect class="sm" style="animation-delay:-{n * 1.25}s" x="{hx + 17}" y="{hy - 12}" width="3" height="3" fill="{t["cloud"] if N else "#f4f4f4"}"/>' for n in range(4)) + g.out())
    # trees
    def tree(x, base, s):
        g = Grid(); r = random.Random(x); g.box(x + 5, base - 11, 3, 11, t['trunk'])
        for a, b, w, h in [(0, -17, 13, 7), (2, -21, 9, 4)]:
            for i in range(w):
                for j in range(h): g[x + a + i, base + b + j] = t['leaf'] if r.random() > .35 else t['leaf2']
        return g.out()
    body += [tree(-3, 60, 1), tree(46, 62, 1), tree(104, 62, 1), tree(189, 62, 1)]
    f = Grid()
    for x in [41, 61, 100, 120, 196]: f[x, 61] = t['grass2']; f[x, 60] = R.choice(['#ff7a9c', '#ffd35c', '#c79bff'])
    body.append(f.out())
    # friends around the fire
    if N: body.append('<radialGradient id="fg"><stop stop-color="#ffb347" stop-opacity=".55"/><stop offset="1" stop-color="#ff8a2b" stop-opacity="0"/></radialGradient><ellipse class="glow" cx="83" cy="58" rx="27" ry="17" fill="url(#fg)"/>')
    def man(x, y, hair, skin, shirt, flip, cls, d, arm=0):
        rows = [r[::-1] for r in MAN] if flip else MAN
        b = art(rows, {'h': hair, 's': skin, 'e': '#1a1320', 'c': shirt, 'p': '#33406b' if N else '#3f57a6', 'k': '#1c1c22'})
        a = f'<g class="wave"><rect x="{-1 if flip else 6}" y="1" width="1" height="5" fill="{shirt}"/><rect x="{-1 if flip else 6}" y="0" width="1" height="1" fill="{skin}"/></g>' if arm else ''
        return f'<g transform="translate({x} {y})"><g class="{cls}" style="animation-delay:-{d}s">{b}{a}</g></g>'
    body.append(man(64, 50, '#5a3420', '#f0c39c', '#8f45ff', 0, 'bob', 0) + man(72, 50, '#e6c25a', '#f5d0ad', '#d9483b', 0, 'bob', .7) + man(91, 50, '#20202a', '#a86f4a', '#3fa45a', 1, 'bob', .4) + man(98, 50, '#a8452c', '#f0c39c', GOLD, 1, 'jump', 0, 1))
    body.append(art(['..o...o..', '..gg.gg..', '..ggggg..'], {'o': '#fff3a8', 'g': '#f0c02f'}, 62, 47).replace('<path', '<path class="bob"'))
    F = [['...r...', '..rr...', '..ror..', '.rooor.', '.royor.', '.oyyyo.'], ['....r..', '...rr..', '.r.ror.', '.rooor.', '.oyyor.', '.oyyyo.'], ['..r....', '..rr.r.', '..rorr.', '.rooor.', '.royyo.', '.oyyyo.']]
    fp = {'r': '#ff5a2c', 'o': '#ff9a2e', 'y': '#ffe066'}
    body.append(''.join(f'<g class="f f{n}">{art(r, fp, 80, 54)}</g>' for n, r in enumerate(F)) + art(['.w.ww.w.w', 'wwwwwwwww'], {'w': '#5b3a26'}, 79, 60))
    body.append(''.join(f'<rect class="sp" style="animation-delay:-{n * .55}s" x="{81 + n * 2 % 5}" y="53" width="1" height="1" fill="#ffc14d"/>' for n in range(5)))
    body.append(f'<g class="gg"><path fill="#fff" d="M95 34h15v9h-8v1h-1v1h-1v-2h-5z"/>{GG}</g>')
    # lake with Sharkle
    clip = 'M' + 'L'.join(f'{x} {bed(x)}L{x + 1} {bed(x)}' for x in range(LX, RX)) + f'L{RX} 64L{LX} 64z'
    body.append(f'<path fill="{t["deep"]}" d="{clip}"/>')
    frames = sharkle()
    body.append(f'<g class="sx"><g class="sy"><g class="sr">{frames}</g></g></g>')
    body.append(f'<path fill="{t["water"]}" opacity=".5" d="{clip}"/>')
    for n, y in enumerate((64, 69, 75)):
        w = ''.join(f'M{x} {y + (x // 9) % 2}h{5 - n}v1h-{5 - n}z' for x in range(LX + 4 + n * 7, RX - 12 - n * 7, 13)); body.append(f'<path class="wv" style="animation-delay:-{n}s" fill="{t["shine"]}" opacity="{.8 - n * .25:.2f}" d="{w}"/>')
    for cls, x in (('s1', 140), ("s2", 162)): body.append(f'<g class="{cls}">' + ''.join(f'<rect x="{x + a}" y="{62 - b}" width="1" height="{h}" fill="{t["shine"]}"/>' for a, b, h in [(-5, 3, 2), (-3, 6, 2), (0, 4, 3), (3, 7, 2), (5, 3, 2), (-6, 0, 1), (6, 0, 1)]) + '</g>')
    if N: body.append(''.join(f'<rect class="ff" style="animation-delay:-{n * .9:.1f}s;animation-duration:{5 + n % 3}s" x="{x}" y="{y}" width="1" height="1" fill="#e8ff8a"/>' for n, (x, y) in enumerate([(42, 52), (58, 47), (112, 50), (118, 56), (190, 55), (8, 50)])))
    css = '''
.tw{animation:tw 4.400s ease-in-out infinite}@keyframes tw{50%{opacity:.25}}
.cl{animation:cl 160s linear infinite}@keyframes cl{to{translate:-200px 0}}
.halo{animation:tw2 5s ease-in-out infinite}@keyframes tw2{50%{opacity:.5}}
.shoot{opacity:0;animation:sh 13s linear infinite}@keyframes sh{0%,60%{translate:150px 2px;opacity:0}61%{opacity:1}66%{translate:96px 29px;opacity:1}67%,100%{translate:92px 31px;opacity:0}}
.sm{animation:sm 5s steps(10) infinite}@keyframes sm{0%{translate:0 0;opacity:.8}100%{translate:9px -22px;opacity:0}}
.sp{animation:spk 2.200s steps(9) infinite}@keyframes spk{0%{translate:0 0;opacity:1}100%{translate:3px -15px;opacity:0}}
.f{opacity:0;animation:f .54s steps(1) infinite}.f0{opacity:1}.f1{animation-delay:-.36s}.f2{animation-delay:-.18s}@keyframes f{0%{opacity:1}33.3%,100%{opacity:0}}
.glow{animation:gw 1.100s ease-in-out infinite alternate}@keyframes gw{from{opacity:.75}}
.bob{animation:bob 1.400s steps(1) infinite}@keyframes bob{50%{translate:0 1px}}
.jump{animation:jp 12s linear infinite}@keyframes jp{0%,40%,47%,54%,100%{translate:0 0}43.500%{translate:0 -5px}50.500%{translate:0 -4px}}
.wave{animation:bob .600s steps(1) infinite}
.gg{opacity:0;animation:gg 12s linear infinite}@keyframes gg{0%,41%{opacity:0;translate:0 2px}43%,60%{opacity:1;translate:0 0}62%,100%{opacity:0;translate:0 0}}
.gl{opacity:0;animation:gl 5s steps(1) infinite}.g2{animation-delay:-2.200s}@keyframes gl{0%{opacity:1}9%{opacity:0}}
.wv{animation:wv 3s steps(3) infinite alternate}@keyframes wv{to{translate:4px 0}}
.ff{animation:ff 6s ease-in-out infinite}@keyframes ff{0%,100%{opacity:0;translate:0 0}30%{opacity:1}50%{translate:5px -6px;opacity:.3}75%{opacity:1;translate:-2px -9px}}
.sx{translate:150px 71px;animation:sx 12s linear infinite}@keyframes sx{0%{translate:139px 0}20%{translate:141px 0}40%{translate:162px 0}48%{translate:164px 0}52%{translate:164px 0}95%{translate:139px 0}100%{translate:139px 0}}
.sy{animation:sy 12s linear infinite}@keyframes sy{0%,16%{translate:0 72px;animation-timing-function:cubic-bezier(.2,.7,.5,1)}29%{translate:0 47px;animation-timing-function:cubic-bezier(.5,0,.8,.3)}41%{translate:0 70px}47%{translate:0 73px}70%{translate:0 74px}100%{translate:0 72px}}
.sr{animation:sr 12s linear infinite}@keyframes sr{0%,14%{transform:none}19%{transform:rotate(-32deg)}29%{transform:rotate(0)}39%{transform:rotate(32deg)}46%,49.900%{transform:none}50%,97.900%{transform:scaleX(-1)}98%,100%{transform:none}}
.s1,.s2{opacity:0;animation:s1 12s linear infinite}.s2{animation-name:s2}
@keyframes s1{0%,18.500%{opacity:0;translate:0 3px}20%{opacity:1;translate:0 -2px}24%,100%{opacity:0;translate:0 3px}}
@keyframes s2{0%,37.500%{opacity:0;translate:0 3px}39.500%{opacity:1;translate:0 -3px}44%,100%{opacity:0;translate:0 3px}}'''
    title = K.DISP.path('It all started in 2021', 800, 176, 124, t['text'], '', .5) + K.BOLD.path('with a few friends and a Minecraft survival server.', 800, 240, 38, t['sub'], '', .5)
    out = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" role="img" aria-label="It all started in 2021 with a few friends and a Minecraft survival server."><style>{css}{SWIM}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><clipPath id="r"><rect width="{W*P}" height="{H*P}" rx="28"/></clipPath>
<g clip-path="url(#r)"><g transform="scale({P})" shape-rendering="crispEdges">{''.join(body)}</g>{title}</g></svg>'''
    out = re.sub(r'(\.\d)00(s|%|")', r'\1\2', out)
    K.save(f'world-{theme}', out)
