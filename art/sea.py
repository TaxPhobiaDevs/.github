"""The closing scene: Sharkle, the pixel shark with headphones of the website, at home."""
import math, random
import kit as K
from kit import CREAM, SWIM, Grid, art, mix, sharkle
W, H, P = 160, 76, 10

def build():
    R = random.Random(4); bands = ['#5fc3ee', '#3fa6e2', '#2f8ad2', '#2570bb', '#1d599f', '#174683']; body = []; g = Grid(); band = 11
    for y in range(H):   # water, darker with depth, with a dithered seam between two bands
        b = min(5, y // band)
        for x in range(W):
            d = y % band - (band - 3); g[x, y] = bands[b + 1] if b < 5 and ((d == 2 and (x + y) % 2 == 0) or (d == 1 and x % 4 == 0) or (d == 0 and x % 8 == 3)) else bands[b]
    body.append(g.out())
    for n, (x, w) in enumerate([(8, 13), (46, 8), (92, 15), (132, 9)]):   # sunlight, in steps
        body.append(f'<path class="ray" style="animation-delay:-{n * 1.7}s" fill="#fff" d="' + ''.join(f'M{x - j * 2} {j * 4}h{w}v4h-{w}z' for j in range(17)) + '"/>')
    body.append('<path class="top" fill="#c9f0ff" d="' + ''.join(f'M{x} {(x // 8) % 2}h6v1h-6z' for x in range(-8, W + 8, 8)) + '"/>')
    g = Grid()
    for x in range(W):
        q = x // 3 * 3; g.box(x, 56 - round(6 * math.sin(q * .05 + .6) + 3 * math.sin(q * .13)), 1, 24, '#164a86'); g.box(x, 62 - round(3 * math.sin(q * .07 + 2.4) + 2 * math.sin(q * .19)), 1, 20, '#123c70')
    body.append(g.out()); g = Grid()
    top = lambda x: 68 - round(1.6 * math.sin(x * .06 + 1) + .8 * math.sin(x * .17))
    for x in range(W):
        for y in range(top(x), H): r = R.random(); g[x, y] = '#ffe9b4' if y == top(x) else '#efcf8c' if r > .16 else '#dcb872' if r > .04 else '#fff3cf'
    body.append(g.out())
    def kelp(x, h, c1, c2, d):   # two poses that alternate
        out = ''
        for n in (0, 1):
            k = Grid()
            for j in range(h):
                s = round(1.4 * math.sin(j * .5 + n * 1.2) * min(1, j / 6)); k.box(x + s, top(x) - j, 2, 1, c1)
                if j % 4 == 2 and j > 2: k.box(x + s + (2 if j % 8 == 2 else -2), top(x) - j, 2, 1, c2)
            out += f'<g class="t slow t{n}" style="animation-delay:-{d + n * .7}s">{k.out()}</g>'
        return out
    body += [kelp(x, h, a, b, d) for x, h, a, b, d in [(6, 27, '#2f9d6b', '#55c98b', 0), (12, 18, '#23835a', '#3fb27a', .4), (19, 10, '#2f9d6b', '#55c98b', .9), (147, 30, '#2f9d6b', '#55c98b', .2), (153, 20, '#23835a', '#3fb27a', .6), (103, 9, '#23835a', '#3fb27a', .3)]]
    def coral(x, rows, c, hi): return art(rows, {'c': c, 'h': hi}, x, top(x + 4) + 1 - len(rows))
    body += [coral(27, ['..h.....h.', '..c..h..c.', 'h.c..c..c.', 'c.cc.c.cc.', 'c..c.c.c.h', 'cc.cccccac', '.cccccc.cc', '...ccccccc', '....cc....'], '#f0567f', '#ff9dba'),
             coral(126, ['...hhhh...', '.hhcccchh.', 'hccchcccch', 'cchccccchc', 'cccccchccc', '.cc.cc.cc.'], '#ff9a4d', '#ffc98a'), coral(41, ['.hh.', 'hcch', 'cccc', 'c.cc'], '#a56bff', '#d2b3ff'), coral(138, ['h..h', 'c.hc', 'cccc', '.cc.'], '#f0567f', '#ff9dba')]
    # an open chest with the crown of TaxPhobia
    body.append(art(['..kkkkkkkkkkkkkk..', '.kwwwwwwwwwwwwwwk.', 'kwwWWWWWWWWWWWWwwk', 'kwkkkkkkkkkkkkkkwk', 'kk....o...o....okk', '......g..ggg..g...', '...o..gg.gRg.gg..o', '..gyg.ggggggggg.gy', 'kkkkkkkkkkkkkkkkkk', 'kwwwwwwwyywwwwwwwk', 'kWWWWWWWykWWWWWWWk', 'kwwwwwwwyywwwwwwwk', 'kwWWWWWWWWWWWWWWwk', 'kkkkkkkkkkkkkkkkkk'], {'k': '#3a2118', 'w': '#9a5c32', 'W': '#7b4526', 'o': '#fff3a8', 'g': '#f0c02f', 'y': '#ffe27a', 'R': '#e0483c'}, 76, 57))
    body.append('<path class="gl" fill="#fffbe0" d="M83 58h1v1h1v1h-1v1h-1v-1h-1v-1h1z"/><path class="gl g2" fill="#fffbe0" d="M92 61h1v1h1v1h-1v1h-1v-1h-1v-1h1z"/>')
    star = ['...o...', '...o...', 'ooooooo', '.ooyoo.', '..ooo..', '.oo.oo.', '.o...o.']; body.append(art(star, {'o': '#ff8a3d', 'y': '#ffc37a'}, 57, 67))
    fish = ['..aaa...a', '.aaaaa.aa', 'aeaaabaaa', 'aaaaab.aa', '..aaa...a']
    def school(cls, pts, pal): return f'<g class="{cls}">' + ''.join(art(fish, pal, x, y) for x, y in pts) + '</g>'
    body.append(school('f1', [(0, 0), (14, 6), (13, -7), (27, 1)], {'a': '#ffc83d', 'b': '#f08a24', 'e': '#1a1320'}) + school('f2', [(0, 0), (12, 5)], {'a': '#ff7d9c', 'b': '#fff', 'e': '#1a1320'}))
    body.append(''.join(f'<rect class="bu" style="animation-delay:-{n * 1.3:.1f}s;animation-duration:{8 + n % 3}s" x="{x}" y="{H}" width="{s}" height="{s}" fill="none" stroke="#d8f4ff" stroke-width="1"/>' for n, (x, s) in enumerate([(24, 3), (52, 2), (118, 3), (136, 2), (70, 2), (150, 3), (100, 2)])))
    shark = {**K.SHARK, 'b': '#8ccbf0', 'B': '#f1fbff', 'h': '#17181f'}
    note = art(['.nnnn', '.n..n', '.n..n', 'nn.nn', 'nn.nn'], {'n': CREAM}); note1 = art(['.nn', '.n.', '.n.', 'nn.', 'nn.'], {'n': '#ffd35c'})
    body.append(f'<g class="sx"><g class="sy"><g transform="translate(80 43) scale(3)">{sharkle(shark)}</g></g><g class="no">{note}</g><g class="no n2">{note1}</g></g>')
    title = K.DISP.path('It all started in 2021', 800, 152, 124, '#0d2347', '', .5) + K.BOLD.path('with a few friends and a Minecraft survival server.', 800, 218, 38, '#0d2347', '', .5)
    css = SWIM + '''.slow{animation-duration:1.4s}
.ray{opacity:.1;animation:ray 7s ease-in-out infinite}@keyframes ray{50%{opacity:.03}}
.top{animation:top 4s steps(8) infinite}@keyframes top{to{translate:8px 0}}
.sy{animation:sy 5s steps(10) infinite alternate}@keyframes sy{from{translate:0 -2px}to{translate:0 3px}}
.sx{animation:sx 14s ease-in-out infinite alternate}@keyframes sx{from{translate:-14px 0}to{translate:14px 0}}
.f1{translate:112px 38px;animation:f1 24s linear -4s infinite}@keyframes f1{from{translate:170px 40px}to{translate:-50px 34px}}
.f2{translate:20px 50px;animation:f2 32s linear -18s infinite}@keyframes f2{from{translate:170px 50px}to{translate:-40px 53px}}
.bu{animation:bu 9s linear infinite}@keyframes bu{to{translate:4px -84px}}
.no{opacity:0;animation:no 4s steps(16) infinite}.n2{animation-delay:-2s}@keyframes no{0%{translate:103px 36px;opacity:0}15%{opacity:1}70%{opacity:1}100%{translate:120px 25px;opacity:0}}
.gl{opacity:0;animation:gl 4s steps(1) infinite}.g2{animation-delay:-1.8s}@keyframes gl{0%{opacity:1}12%{opacity:0}}'''
    K.save('sharkle', f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W * P} {H * P}" role="img" aria-label="Sharkle, the pixel shark with headphones. It all started in 2021 with a few friends and a Minecraft survival server."><style>{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><clipPath id="r"><rect width="{W * P}" height="{H * P}" rx="32"/></clipPath>
<g clip-path="url(#r)"><g transform="scale({P})" shape-rendering="crispEdges">{''.join(body)}</g>{title}</g></svg>''')
