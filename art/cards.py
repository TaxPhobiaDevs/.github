"""One card per app. Each one shows the real app and a pixel scene that says what it is for."""
import math, random, re
import kit as K
from kit import BODY, BOLD, CREAM, DISP, GOLD, JET, LINE, MAN, SHADOW, SOFT, SWIM, Grid, art, mix, pixels, png, rect, sharkle, shot, svg, title, window

def read(name): return (K.SRC / name).read_text(encoding='utf-8')

def ritmo():
    k = 1152 / 2160; T = 11; rnd = random.Random(3)
    icon = re.sub(r' id="(Icon|Vector|Group)[^"]*"', '', read('ritmo-icon.svg')).replace('width="512" height="512"', 'width="132" height="132"', 1)
    # The equaliser is a sea in two layers, with Sharkle swimming between them.
    def sea(cls, low, high, pal, phase):
        out = ''
        for i in range(29):
            h = round(low + (high - low) * (.5 + .5 * math.sin(i * .62 + phase)))
            out += f'<g class="e{i % 4}" style="animation-duration:{rnd.uniform(1.5, 2.6):.2f}s;animation-delay:-{rnd.uniform(0, 3):.2f}s">' + ''.join(rect(4 + i * 22, 724 - (h - j) * 22, 15, 15, pal[min(j, len(pal) - 1)]) for j in range(h)) + '</g>'
        return f'<g class="{cls}">{out}</g>'
    back = sea('b', 4, 8, ['#4b2f7d', '#442a72', '#3c2566', '#35205b', '#2e1b50'], 0)
    front = sea('a', 3, 5, ['#b48bf7', '#8f5fe0', '#7446c4', '#5d36a3', '#4b2b86'], 2)
    lines = ['Everybody in the room,', 'pass the aux around.', 'One more song tonight,', 'and nobody skips it.']
    px, py = 640 + 516 * k, 72 + 102 * k; words = css = ''; t = .5; n = 0
    for row, line in enumerate(lines):
        x = px + 44
        for w in line.split():
            p = t / T * 100; css += f'@keyframes w{n}{{0%,{p:.1f}%{{opacity:.3}}{p + 2:.1f}%,91%{{opacity:1}}96%,100%{{opacity:.3}}}}'
            words += BOLD.path(w, x, py + 172 + row * 88, 44, '#fff', f'class="w" style="animation-name:w{n}"'); x += BOLD.width(w + ' ', 44); t += .2 + .045 * len(w); n += 1
        t += .45
    svg('ritmo', 1600, 720, 'Ritmo: your music, with lyrics that follow every word', f'''
.w{{animation:w0 {T}s linear -4s infinite}}{css}{SWIM}
.e0,.e1,.e2,.e3{{animation:e0 2s steps(1) infinite}}.e1{{animation-name:e1}}.e2{{animation-name:e2}}.e3{{animation-name:e3}}
@keyframes e0{{0%{{translate:0 0}}20%{{translate:0 44px}}40%{{translate:0 22px}}60%{{translate:0 44px}}80%{{translate:0 22px}}}}
@keyframes e1{{0%{{translate:0 44px}}25%{{translate:0 0}}45%{{translate:0 44px}}65%{{translate:0 22px}}85%{{translate:0 66px}}}}
@keyframes e2{{0%{{translate:0 22px}}15%{{translate:0 44px}}50%{{translate:0 0}}70%{{translate:0 44px}}90%{{translate:0 0}}}}
@keyframes e3{{0%{{translate:0 44px}}30%{{translate:0 22px}}55%{{translate:0 44px}}75%{{translate:0 0}}}}
.sw{{translate:300px 0;animation:sw 16s linear -6s infinite}}@keyframes sw{{from{{translate:-110px 0}}to{{translate:760px 0}}}}
.bb{{animation:bb 1.6s ease-in-out infinite}}@keyframes bb{{0%,100%{{transform:translateY(8px) rotate(5deg)}}50%{{transform:translateY(-10px) rotate(-6deg)}}}}''',
        back + f'<g class="sw"><g transform="translate(0 608)"><g class="bb">{pixels(7, 0, 0, sharkle())}</g></g></g>' + front
        + title(72, icon, 'Ritmo', 'Your music, with lyrics', 'that follow every word') + window('w', 640, 72, 1100, 700, shot('ritmo.jpg', (0, 0, 2062, 1312), (1430, 910)))
        + '<linearGradient id="p" x2=".5" y2="1"><stop stop-color="#4a2c4a"/><stop offset=".45" stop-color="#2b1b33"/><stop offset="1" stop-color="#241929"/></linearGradient>'
        + rect(px, py, 1128 * k, 640, 'url(#p)', 12) + words, 11)

# Legionary, 16 wide; the legs are drawn apart so they can step.
SOLDIER = ['.............t..', '....rrrrr....t..', '..rrrrrrrr...w..', '.rrrrRssssS..w..', '.rrr.ssssssS.w..', '.rr..sSSSSSS.w..', '.rr..skkekk..w..', '.....skkkkk..w..', '.....SSskk...w..', '....RRRRRRR..w..', '...RRgRRRgRRkk..',
           '...RgRRRRRgRkw..', '...RRRgggRRR.w..', '...RRRgygRRR.w..', '...RRRgggRRR.w..', '...RgRRRRRgR.w..', '...RRgRRRgRR.w..', '....RRRRRRR..w..']
BEARER = ['..........g.g...', '..........ggg...', '.......ggggggggg', '........wRRRRRR.', '....rrrrwRRgRRR.', '..rrrrrrwRgggRR.', '.rrrRsssSRRgRRR.', '.rrr.ssssRRRRRR.', '.rr..sSSSyRyRyR.', '.rr..skkekw.....', '.....skkkkw.....', '.....SSskkw.....',
          '....rrrrrrw.....', '...srrrrrkkk....', '...sSrrrrrw.....', '....SSgSSrw.....', '....rrrrrrw.....', '....r.r.r.w.....']
LEGS = [['.....kk..kk.....', '....kk....kk....', '...bbb....bbb...'], ['......kkkk......', '......kkkk......', '......bbbbb.....']]
ROMAN = {'r': '#c8372f', 'R': '#a62a26', 's': '#c9d3dc', 'S': '#8493a1', 'k': '#e0ac83', 'e': '#1a1320', 'g': '#e3bb2c', 'y': '#fff0a0', 'w': '#8a6440', 't': '#dfe7ee', 'b': '#6b4326'}

def legio():
    T = 10; rnd = random.Random(5); P = 6; G = Grid()
    # An aqueduct on the horizon, then the paved road.
    for x in range(0, 118):
        for y in range(3, 25):
            a, b = x % 14 - 7, x % 7 - 3
            arch = y > 11 and abs(a) < 5 and not (y < 15 and abs(a) > y - 10) or 5 < y < 10 and abs(b) < 2 + (y > 6)
            if not arch: G[x, y] = '#21303d' if y in (3, 10, 11) else '#1a2631' if (x + y * 3) % 11 else '#223240'
    for x in range(0, 118):
        for y in range(25, 31): G[x, y] = '#5d6873' if y == 25 else mix('#39434d', '#4a5661', random.Random((x + (y // 2 % 2) * 4) // 8 * 31 + y // 2).random()) if (x + (y // 2 % 2) * 4) % 8 and y % 2 else '#2b333b'
    def man(rows): return art(rows, ROMAN) + ''.join(f'<g class="t t{n}">{art(l, ROMAN, 0, 18)}</g>' for n, l in enumerate(LEGS))
    column = ''.join(f'<g transform="translate({n * 17} 4)"><g class="st" style="animation-delay:-{(n % 2) * .25}s">{man(BEARER if n == 4 else SOLDIER)}</g></g>' for n in range(5))
    march = f'<g class="m">{"".join(f"<g transform={chr(34)}translate({n * 92 - 92} 0){chr(34)}>{column}</g>" for n in range(3))}</g>'
    S = 46; cal = rect(0, 0, 360, 420, '#0b0b0c', 20, f'stroke="{LINE}" stroke-width="2"') + BOLD.path('Play activity', 24, 50, 27, '#fff') + BODY.path('October 2026', 24, 82, 20, '#a5a5a8')
    cal += '<linearGradient id="g"><stop stop-color="#3d3e44"/><stop offset="1" stop-color="#8df0f2"/></linearGradient>' + rect(212, 68, 124, 12, 'url(#g)', 6); css = ''
    for n, name in enumerate(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']): cal += BODY.path(name, 24 + n * S + 18, 122, 15, '#a5a5a8', '', .5)
    for day in range(1, 32):
        c, r = (day + 2) % 7, (day + 2) // 7; x, y = 24 + c * S, 138 + r * 54; hours = min(1, rnd.random() ** 1.3 * (1.25 if c >= 4 else .8))
        cal += rect(x, y, 37, 40, '#34353a', 9) + BOLD.path(str(day), x + 18.5, y + 26, 17, '#e8e8ea', '', .5)
        if hours > .12:
            p = 4 + day * 1.5; css += f'@keyframes y{day}{{0%,{p:.1f}%{{opacity:0}}{p + 2:.1f}%,92%{{opacity:1}}97%,100%{{opacity:0}}}}'
            cal += f'<g class="y" style="animation-name:y{day}">' + rect(x, y, 37, 40, mix('#3d3e44', '#8df0f2', hours), 9) + BOLD.path(str(day), x + 18.5, y + 26, 17, '#0b0b0c' if hours > .42 else '#fff', '', .5) + '</g>'
    svg('legio', 1600, 720, 'Legio: all your games, each with its own settings', f'''
.y{{animation:y1 {T}s linear -4s infinite}}{css}{SWIM}
.m{{animation:m 17s steps(92) infinite}}@keyframes m{{to{{translate:92px 0}}}}
.st{{animation:st .5s steps(1) infinite}}@keyframes st{{50%{{translate:0 -1px}}}}''',
        pixels(P, 896, 534, G.out() + march) + title(1040, f'<image width="132" height="132" href="{png("legio-icon.png", 264)}"/>', 'Legio', 'All your games, each', 'with its own settings')
        + window('w', -20, 72, 930, 700, shot('legio.png', (264, 33, 264 + 1378, 33 + 1037), (1210, 911)))
        + SHADOW + f'<g transform="translate(612 172) rotate(-4)"><g filter="url(#sh)">{rect(0, 0, 360, 420, "#0b0b0c", 20)}</g>{cal}</g>', 12, (1030, 1600))

PIECES = {
 'P': ['...ccs...', '..cccss..', '..cccss..', '...ccs...', '.ccccsss.', '...ccs...', '...ccs...', '..cccss..', '.cccccss.', 'ccccccsss'],
 'R': ['cc.ccs.cs.', 'cc.ccs.cs.', 'ccccccccs.', '.cccccss..', '..ccccs...', '..ccccs...', '..ccccs...', '..ccccs...', '..ccccs...', '.cccccss..', 'cccccccss.', 'ccccccccss'],
 'N': ['....c..c.....', '...cccccs....', '..ccccccss...', '.cceccccsss..', 'cccccccccss..', 'ceccccccccss.', 'ccccccccccss.', '.ccc.ccccsss.', '....cccccsss.', '...cccccssss.', '..ccccccsss..', '..cccccssss..', '.ccccccccsss.', 'ccccccccccsss'],
 'Q': ['....yy....', 'y...cc...y', 'cc.cccs.cs', 'ccccccccss', '.cccccccs.', '.ccccccss.', '..ccccss..', '...cccs...', '..ccccss..', '...cccs...', '...cccs...', '..ccccss..', '.ccccccss.', 'ccccccccss', 'ccccccccss'],
 'K': ['....yy....', '...yyyy...', '....yy....', '..cccccs..', '.ccccccss.', '.ccccccss.', '..ccccss..', '...cccs...', '..ccccss..', '...cccs...', '...cccs...', '...cccs...', '..ccccss..', '.ccccccss.', 'ccccccccss', 'ccccccccss']}
IVORY, BRASS = {'c': CREAM, 's': '#b8a888', 'e': JET, 'y': '#fff'}, {'c': GOLD, 's': '#9a7612', 'e': JET, 'y': '#fff3a8'}

def taxchess():
    k = .78; bx, by, q = 495 + 213 * k, 36 + 86 * k, 91 * k; dark, pale = '#4f78a5', '#e8e6d1'
    body = lambda p: re.sub(r'<svg[^>]*>|</svg>', '', read(f'pieces/{p}.svg'))
    sq = lambda s: (bx + (ord(s[0]) - 97) * q, by + (8 - int(s[1])) * q)
    def put(p, s, cls=''):
        x, y = sq(s); u = f'<use href="#{p}" transform="translate({x:.1f} {y:.1f}) scale({q / 45:.4f})"/>'; return f'<g class="{cls}">{u}</g>' if cls else u
    board = rect(bx, by, 8 * q, 8 * q, pale, 5) + f'<path fill="{dark}" d="' + ''.join(f'M{bx + f * q:.2f} {by + r * q:.2f}h{q:.2f}v{q:.2f}h-{q:.2f}z' for f in range(8) for r in range(8) if (f + r) % 2) + '"/>'
    board += ''.join(rect(*sq(s), q, q, '#f0cf3a', 0, f'class="{c}" fill-opacity=".62"') for s, c in [('b3', 'h1'), ('b8', 'h1'), ('d7', 'h2'), ('b8', 'h2'), ('d1', 'h3'), ('d8', 'h3')])
    board += '<radialGradient id="mate"><stop stop-color="#ff2b1c"/><stop offset=".55" stop-color="#e0301c" stop-opacity=".8"/><stop offset="1" stop-color="#e0301c" stop-opacity="0"/></radialGradient>' + rect(*sq('e8'), q, q, 'url(#mate)', 0, 'class="km"')
    for n in range(8): board += BOLD.path(str(8 - n), bx + 5, by + n * q + 16, 13, pale if n % 2 else dark) + BOLD.path('abcdefgh'[n], bx + (n + 1) * q - 5, by + 8 * q - 6, 13, dark if n % 2 else pale, '', 1)
    # Morphy against the Duke of Brunswick and Count Isouard, Paris 1858, before 16. Qb8+
    for p, ss in {'wK': 'c1', 'wB': 'g5', 'wP': 'a2 b2 c2 e4 f2 g2 h2', 'bK': 'e8', 'bQ': 'e6', 'bR': 'h8', 'bB': 'f8', 'bP': 'a7 e5 f7 g7 h7'}.items(): board += ''.join(put(p, s) for s in ss.split())
    board += put('wR', 'd1', 'pr') + put('wQ', 'b3', 'pq') + put('bN', 'd7', 'pn')
    # A row of pieces on a chequered floor; the knight jumps over the pawns, as only a knight can.
    P = 6; floor = Grid()
    for x in range(0, 107):
        for y in range(22, 31):
            tile = (x // 7 + (y - 22) // 3) % 2; floor[x, y] = mix('#c9a021' if tile else '#4a3a0c', JET, (y - 22) // 3 * .22)
    stand = lambda name, x, pal: art(PIECES[name], pal, x, 22 - len(PIECES[name]))
    row = stand('R', 4, BRASS) + stand('P', 35, IVORY) + stand('P', 47, IVORY) + stand('Q', 77, BRASS) + stand('K', 91, BRASS)
    knight = f'<g class="kx"><g class="ky"><g class="kf">{art([r[::-1] for r in PIECES["N"]], IVORY, -6, -14)}</g></g></g>'
    note = rect(0, 0, 296, 270, '#1d1d1d', 18, f'stroke="{LINE}" stroke-width="2"') + BOLD.path('The Opera Game', 24, 48, 27, '#fff') + BODY.path('Morphy, Paris 1858', 24, 80, 21, '#b5b0a4')
    for n, (no, mv) in enumerate([('16.', 'Qb8+'), ('', 'Nxb8'), ('17.', 'Rd8#')]):
        y = 104 + n * 50; text = lambda a, b: BOLD.path(no, 32, y + 31, 24, a) + BOLD.path(mv, 84, y + 31, 26, b)
        note += text('#8f8a80', '#fff') + f'<g class="h{n + 1}">' + rect(16, y, 264, 44, GOLD, 9) + text(JET, JET) + '</g>'
    v = lambda a, b: f'translate:{sq(b)[0] - sq(a)[0]:.1f}px {sq(b)[1] - sq(a)[1]:.1f}px'
    Q, N, R, E = v('b3', 'b8'), v('d7', 'b8'), v('d1', 'd8'), 'animation-timing-function:ease-in-out'
    icon = re.sub(r'<style>.*?</style>|<!--.*?-->', '', read('taxchess-icon.svg'), flags=re.S).replace('<svg ', '<svg width="132" height="132" ', 1)
    defs = ''.join(f'<g id="{p}">{body(p)}</g>' for p in ['wK', 'wQ', 'wR', 'wB', 'wP', 'bK', 'bQ', 'bR', 'bB', 'bN', 'bP'])
    svg('taxchess', 1600, 720, 'TaxChess: chess with friends, right in the browser', f'''
.pq,.pn,.pr,.h1,.h2,.h3,.km{{animation:pq 11s linear infinite}}.pn{{animation-name:pn}}.pr{{animation-name:pr}}
.h1{{animation-name:h1}}.h2{{animation-name:h2}}.h3{{animation-name:h3}}.km{{animation-name:km}}.h1,.h2,.h3,.km{{opacity:0}}
@keyframes pq{{0%,14%{{translate:0 0;opacity:1;{E}}}19%,34%{{{Q};opacity:1}}35%,96%{{{Q};opacity:0}}96.1%{{translate:0 0;opacity:0}}100%{{translate:0 0;opacity:1}}}}
@keyframes pn{{0%,30%{{translate:0 0;opacity:1;{E}}}35%,92%{{{N};opacity:1}}95%{{{N};opacity:0}}96%{{translate:0 0;opacity:0}}100%{{translate:0 0;opacity:1}}}}
@keyframes pr{{0%,48%{{translate:0 0;opacity:1;{E}}}54%,92%{{{R};opacity:1}}95%{{{R};opacity:0}}96%{{translate:0 0;opacity:0}}100%{{translate:0 0;opacity:1}}}}
@keyframes h1{{0%,14%{{opacity:0}}15%,30%{{opacity:1}}31%,100%{{opacity:0}}}}@keyframes h2{{0%,30%{{opacity:0}}31%,48%{{opacity:1}}49%,100%{{opacity:0}}}}
@keyframes h3{{0%,48%{{opacity:0}}49%,92%{{opacity:1}}95%,100%{{opacity:0}}}}@keyframes km{{0%,54%{{opacity:0}}57%{{opacity:1}}62%{{opacity:.5}}67%,92%{{opacity:1}}95%,100%{{opacity:0}}}}
.kx{{translate:24px 0;animation:kx 7s linear infinite}}@keyframes kx{{0%,20%{{translate:24px 0}}32%,70%{{translate:67px 0}}82%,100%{{translate:24px 0}}}}
.ky{{translate:0 22px;animation:ky 7s linear infinite}}@keyframes ky{{0%,16%{{translate:0 22px}}18%{{translate:0 23px}}20%{{translate:0 22px;animation-timing-function:cubic-bezier(.2,.7,.6,1)}}26%{{translate:0 10px;animation-timing-function:cubic-bezier(.4,0,.8,.3)}}32%,66%{{translate:0 22px}}68%{{translate:0 23px}}70%{{translate:0 22px;animation-timing-function:cubic-bezier(.2,.7,.6,1)}}76%{{translate:0 10px;animation-timing-function:cubic-bezier(.4,0,.8,.3)}}82%,100%{{translate:0 22px}}}}
.kf{{animation:kf 7s steps(1) infinite}}@keyframes kf{{0%{{transform:none}}45%{{transform:scaleX(-1)}}95%{{transform:none}}}}''',
        '<!-- Chess pieces on the board: cburnett set by Colin M.L. Burnett, GPL-2.0-or-later, from github.com/lichess-org/lila --><defs>' + defs + '</defs>'
        + pixels(P, 0, 548, floor.out() + row + knight) + title(72, icon, 'TaxChess', 'Chess with friends,', 'right in the browser')
        + window('w', 640, 36, 978.12, 702, shot('taxchess.png', (186, 0, 1440, 900), (1254, 900), 88)) + board
        + SHADOW + f'<g transform="translate(1268 214) rotate(3)"><g filter="url(#sh)">{rect(0, 0, 296, 270, "#1d1d1d", 18)}</g>{note}</g>', 13)

def requiem():
    # A little game is played, and the shortcut keeps the moment that just happened.
    X, Y, P, GW, GH, T = 800, 44, 6, 122, 44, 9; far, land = Grid(), Grid()
    sky = ''.join(rect(0, y, GW, h, c) for y, h, c in [(0, 12, '#1b1240'), (12, 10, '#2c1b63'), (22, 10, '#452a86'), (32, 12, '#6a3f9e')])
    rnd = random.Random(8); sky += ''.join(rect(rnd.randrange(GW), rnd.randrange(20), 1, 1, '#c9b8ff') for _ in range(22))
    for x in range(GW * 2):
        q = x % GW // 3 * 3; h = 27 - round(5 * math.sin(q / GW * 2 * math.pi) + 3 * math.sin(q / GW * 6 * math.pi)); far.box(x, h, 1, 12, '#2a1d57')
    for n, x in enumerate(range(6, GW * 2, 122 // 4 + 1)):
        x = (n % 4) * 31 + 6 + n // 4 * GW; h = 9 + n % 4 * 3 % 5; far.box(x + 3, 38 - h, 2, h, '#2a1b38'); far.box(x, 32 - h, 8, 6, '#1f4a3c'); far.box(x + 1, 29 - h, 6, 3, '#276049')
    for x in range(GW + 24):
        for y in range(36, GH): land[x, y] = ('#5cc46f' if y < 37 else '#3f9a55') if y < 38 or (y == 38 and x % 4 < 2) else '#5a3a4a' if (x % 24 // 3 + y // 2) % 3 else '#4b2f40'
    pal = {'h': '#5a3420', 's': '#f0c39c', 'e': '#1a1320', 'c': '#8f45ff', 'p': '#4560b8', 'k': '#101010'}
    run = art(MAN[:9], pal) + f'<g class="t">{art([".pp.pp", "pp...p", "k....k"], pal, 0, 9)}</g><g class="t t1">{art(["..pp..", "..pp..", "..kk.."], pal, 0, 9)}</g>'
    slime = art(['...gggg...', '..gggggg..', '.gGeggeGg.', '.gggggggg.', 'gggggggggg', 'GGGGGGGGGG'], {'g': '#6fe07f', 'G': '#3fa658', 'e': '#123018'})
    crown = art(['o...o...o', 'gg.ggg.gg', 'ggggRgggg', 'ddddddddd'], {'o': '#fff3a8', 'g': '#f0c02f', 'R': '#e0483c', 'd': '#a8761a'})
    burst = ''.join(rect(a, b, 1, 1, c) for a, b, c in [(-9, 0, '#fff3a8'), (9, 0, '#fff3a8'), (0, -8, '#fff'), (-6, -6, '#f0c02f'), (6, -6, '#f0c02f'), (-7, 5, '#fff'), (7, 5, '#fff'), (0, 8, '#f0c02f')])
    moon = rect(98, 5, 9, 9, '#f4eecb') + rect(100, 7, 2, 2, '#d8cfa2') + rect(103, 10, 2, 2, '#d8cfa2')
    game = sky + moon + f'<g class="fa">{far.out()}</g><g class="la">{land.out()}</g><g class="sl"><g class="sq">{slime}</g></g><g class="cr">{crown}</g><g transform="translate(38 24)"><g class="ju">{run}<g class="won" transform="translate(-1.5 -4)">{crown}</g></g></g><g transform="translate(41 13)"><g class="bu">{burst}</g></g>'
    # Timeline: ticks slide by, the part being kept lights up.
    ty = Y + GH * P + 22; ticks = lambda c: ''.join(rect(X + i * 12, ty + 15 - h * 5, 6, h * 10, c) for i, h in enumerate([1 + round(1.1 + 1.1 * math.sin(i * .9) * math.sin(i * .37 + 1)) for i in range(61)]))
    body = f'<clipPath id="g"><rect width="{GW}" height="{GH}" rx="2"/></clipPath>' + pixels(P, X, Y, f'<g clip-path="url(#g)">{game}<rect class="fl" width="{GW}" height="{GH}" fill="#fff"/></g>')
    body += f'<rect x="{X}" y="{Y}" width="{GW * P}" height="{GH * P}" rx="12" fill="none" stroke="{LINE}" stroke-width="3"/><circle class="rec" cx="{X + 28}" cy="{Y + 28}" r="9" fill="#ff4438"/>'
    body += ticks('#4a4a4a') + f'<clipPath id="k"><rect class="kp" x="{X + 300}" y="{ty - 10}" width="432" height="50"/></clipPath><g class="sv"><g clip-path="url(#k)">{ticks("#fff")}</g><rect x="{X + 292}" y="{ty - 8}" width="438" height="46" rx="10" fill="none" stroke="#fff" stroke-width="3"/></g>'
    ky = ty + 62
    def key(x, w, t): return rect(x, ky + 7, w, 64, '#050505', 13) + f'<g class="k">{rect(x, ky, w, 64, "#2a2a2a", 13, "stroke=%s#555%s stroke-width=%s2%s" % ((chr(34),) * 4))}{BOLD.path(t, x + w / 2, ky + 41, 28, CREAM, "", .5)}</g>'
    body += key(X, 88, 'Alt') + BOLD.path('+', X + 105, ky + 41, 28, '#8a8577', '', .5) + key(X + 122, 100, 'F10')
    body += f'<g class="ok">{rect(X + 292, ky, 224, 64, "#fff", 13)}<path d="M{X + 314} {ky + 33}l10 10 19-21" fill="none" stroke="{JET}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>{BOLD.path("Clip saved", X + 358, ky + 42, 27, JET)}</g>'
    mark = ''.join(re.findall(r'<path id="hold"[^>]*/>|<circle[^>]*/>', read('requiem-icon.svg')))
    svg('requiem', 1600, 500, 'Requiem: save the last minutes of your game. Coming soon.', f'''{SWIM}.t{{animation-duration:.36s}}.t1{{animation-delay:-.18s}}
.fa{{animation:fa 36s linear infinite}}@keyframes fa{{to{{translate:-{GW}px 0}}}}
.la{{animation:la .9s steps(24) infinite}}@keyframes la{{to{{translate:-24px 0}}}}
.sl{{translate:-20px 30px;animation:sl {T}s linear infinite}}@keyframes sl{{0%{{translate:130px 30px}}30%,100%{{translate:-50px 30px}}}}
.sq{{animation:sq .5s steps(1) infinite}}@keyframes sq{{50%{{translate:0 -1px}}}}
.cr{{translate:140px 10px;animation:cr {T}s linear infinite}}@keyframes cr{{0%,20%{{translate:140px 9px;opacity:1}}42%{{translate:36px 9px;opacity:1}}42.1%,100%{{translate:36px 9px;opacity:0}}}}
.won{{opacity:0;animation:won {T}s steps(1) infinite}}@keyframes won{{0%{{opacity:0}}42%{{opacity:1}}97%{{opacity:0}}}}
.ju{{animation:ju {T}s linear infinite}}@keyframes ju{{0%,8%{{translate:0 0;animation-timing-function:cubic-bezier(.2,.7,.6,1)}}14%{{translate:0 -15px;animation-timing-function:cubic-bezier(.4,0,.8,.3)}}21%,36%{{translate:0 0;animation-timing-function:cubic-bezier(.2,.7,.6,1)}}42%{{translate:0 -13px;animation-timing-function:cubic-bezier(.4,0,.8,.3)}}48%,100%{{translate:0 0}}}}
.bu{{opacity:0;animation:bu {T}s linear infinite}}@keyframes bu{{0%,41.9%{{opacity:0;transform:scale(.3)}}42%{{opacity:1;transform:scale(.4)}}50%{{opacity:0;transform:scale(1.6)}}100%{{opacity:0}}}}
.rec{{animation:rec 1.2s steps(1) infinite}}@keyframes rec{{50%{{opacity:.25}}}}
.fl{{opacity:0;animation:fl {T}s linear infinite}}@keyframes fl{{0%,53%{{opacity:0}}54%{{opacity:.75}}59%,100%{{opacity:0}}}}
.k{{animation:k {T}s linear infinite}}@keyframes k{{0%,50.5%,57%,100%{{translate:0 0}}52%,55%{{translate:0 7px}}}}
.sv,.ok{{animation:sv {T}s linear infinite}}.ok{{animation-name:ok}}
@keyframes sv{{0%,54%{{opacity:0}}57%,92%{{opacity:1}}96%,100%{{opacity:0}}}}@keyframes ok{{0%,58%{{opacity:0;translate:-24px 0}}61%,92%{{opacity:1;translate:0 0}}96%,100%{{opacity:0;translate:0 0}}}}''',
        body + f'<g transform="translate(72 74)">{rect(0, 0, 120, 120, "#000", 28, "stroke=%s#3c3c3c%s stroke-width=%s2%s" % ((chr(34),) * 4))}<g fill="#fff" transform="translate(25 25) scale(1.09)">{mark}</g></g>'
        + DISP.path('Requiem', 68, 326, 130) + BODY.path('Save the last minutes', 72, 402, 38, SOFT) + BODY.path('of your game.', 72, 448, 38, SOFT) + BOLD.path('Coming soon', 72 + BODY.width('of your game. ', 38) + 10, 448, 34, GOLD), 14)

def button(name, text, icon, main):
    fg, bg = (JET, GOLD) if main else (CREAM, JET); w = round(76 + BOLD.width(text, 17)); edge = '' if main else ' stroke="#555" stroke-width="1.5"'
    # The empty strip on the right is the gap between two buttons.
    K.save(name, f'<svg xmlns="http://www.w3.org/2000/svg" width="{w + 8}" height="44" viewBox="0 0 {w + 8} 44" role="img" aria-label="{text}"><rect x="1" y="1" width="{w - 2}" height="42" rx="8" fill="{bg}"{edge}/><g transform="translate(20 11)" fill="none" stroke="{fg}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{icon.replace("FG", fg)}</g>{BOLD.path(text, 52, 28, 17, fg)}</svg>')

def build():
    ritmo(); legio(); taxchess(); requiem()
    disc = re.search(r' d="([^"]+)"', read('discord-icon.svg')).group(1)
    button('discord', 'Join our Discord', f'<path stroke="none" fill="FG" transform="scale(.92)" d="{disc}"/>', 1)
    button('website', 'Website', '<path d="M2 6l5 4 4-7 4 7 5-4-2.5 12h-13z"/>', 0)
    button('download', 'Download', '<path d="M11 2v12M6 9.5l5 5 5-5M3 20h16"/>', 1)
    button('play', 'Play now', '<path fill="FG" d="M5 3l14 8-14 8z"/>', 1)
    button('source', 'View the code', '<path d="M7 5l-6 6 6 6M15 5l6 6-6 6"/>', 0)
