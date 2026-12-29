"""One card per app, made from the real logo, colours and screenshots of the app."""
import base64, io, math, random, re
from PIL import Image
import kit as K
from kit import BODY, BOLD, CREAM, DISP, GOLD, JET, LINE, SWIM, Grid, art, mix, pixels, rect, sharkle, shot, window

def read(name): return (K.SRC / name).read_text(encoding='utf-8')

W, H = 1600, 760
BRIGHT = {**K.SHARK, 'b': '#6fb0dd', 'h': '#15161c'}   # Sharkle under water
def card(name, label, css, body):
    K.save(name, f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{label}"><style>{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="24"/></filter>
<clipPath id="r"><rect width="{W}" height="{H}" rx="32"/></clipPath><g clip-path="url(#r)">{body}</g></svg>''')
def shade(x, y, w, h, r=20): return rect(x + 6, y + 26, w - 12, h, '#000', r, 'opacity=".5" filter="url(#sh)"')
def title(x, icon, name, l1, l2, ink, soft): return f'<g transform="translate({x} 82)">{icon}</g>' + DISP.path(name, x - 4, 362, 156 if len(name) < 8 else 138, ink) + BODY.path(l1, x, 446, 42, soft) + BODY.path(l2, x, 498, 42, soft)

def ritmo():
    rnd = random.Random(3)
    icon = re.sub(r' id="(Icon|Vector|Group)[^"]*"', '', read('ritmo-icon.svg')).replace('width="512" height="512"', 'width="132" height="132"', 1)
    bars = ''
    for i in range(24):
        h = round(70 + 95 * (.5 + .5 * math.sin(i * .75)) * (.6 + .4 * math.sin(i * .31 + 1)) + rnd.random() * 40)
        bars += f'<rect class="e" style="animation-duration:{rnd.uniform(1.1, 2.2):.2f}s;animation-delay:-{rnd.uniform(0, 3):.2f}s" x="{-2 + i * 27}" y="{746 - h}" width="15" height="{h + 40}" rx="7.5"/>'
    w, h = 1000, 625
    card('ritmo', 'Ritmo: your music, with lyrics that follow every word', '.e{transform-origin:0 760px;animation:e 1.6s ease-in-out infinite alternate}@keyframes e{from{transform:scaleY(.35)}}.fl{animation:fl 7s ease-in-out infinite}@keyframes fl{50%{translate:0 -14px}}',
        '<linearGradient id="b" x2="1" y2="1"><stop stop-color="#241046"/><stop offset=".5" stop-color="#6b2a86"/><stop offset="1" stop-color="#d23c74"/></linearGradient>' + rect(0, 0, 1600, 760, 'url(#b)')
        + ''.join(f'<circle cx="1330" cy="330" r="{q}" fill="none" stroke="#fff" stroke-opacity=".09" stroke-width="3"/>' for q in range(330, 1300, 46))
        + f'<linearGradient id="e" gradientUnits="userSpaceOnUse" y1="560" x2="0" y2="760"><stop stop-color="#ff7aa8"/><stop offset="1" stop-color="#8f45ff"/></linearGradient><g fill="url(#e)">{bars}</g>'
        + title(72, icon, 'Ritmo', 'Your music, with lyrics', 'that follow every word', CREAM, CREAM)
        + shade(640, 84, w, h) + window('w', 640, 84, w, h, shot('ritmo.png', (0, 0, 2160, 1350), (1400, 875), 86))
        + f'<g transform="translate(1212 96) rotate(5)"><g class="fl">{shade(0, 0, 330, 587, 24)}{window("v", 0, 0, 330, 587, shot("ritmo-replay.jpg", (0, 0, 1080, 1920), (660, 1174), 86), 24)}</g></g>')

def legio():
    T = 10; rnd = random.Random(5)
    # The liquid metal of the icon: the strip beside the helmet, mirrored until it fills the card.
    im = Image.open(K.SRC / 'legio-icon.png').convert('RGB').crop((985, 210, 1262, 600)).resize((540, 760), Image.LANCZOS); wide = Image.new('RGB', (1620, 760))
    for n in range(3): wide.paste(im.transpose(Image.FLIP_LEFT_RIGHT) if n % 2 else im, (1060 - n * 540, 0))
    b = io.BytesIO(); wide.crop((0, 0, 1600, 760)).save(b, 'JPEG', quality=84); metal = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    helmet = re.search(r' d="([^"]+)"', read('legio.svg')).group(1)
    S = 46; cal = rect(0, 0, 360, 420, '#0b0b0c', 20, f'stroke="{LINE}" stroke-width="2"') + BOLD.path('Play activity', 24, 50, 27, '#fff') + BODY.path('October 2026', 24, 82, 20, '#a5a5a8')
    cal += '<linearGradient id="g"><stop stop-color="#3d3e44"/><stop offset="1" stop-color="#8df0f2"/></linearGradient>' + rect(212, 68, 124, 12, 'url(#g)', 6); css = ''
    for n, name in enumerate(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']): cal += BODY.path(name, 24 + n * S + 18, 122, 15, '#a5a5a8', '', .5)
    for day in range(1, 32):
        c, r = (day + 2) % 7, (day + 2) // 7; x, y = 24 + c * S, 138 + r * 54; hours = min(1, rnd.random() ** 1.3 * (1.25 if c >= 4 else .8))
        cal += rect(x, y, 37, 40, '#34353a', 9) + BOLD.path(str(day), x + 18.5, y + 26, 17, '#e8e8ea', '', .5)
        if hours > .12:
            p = 4 + day * 1.5; css += f'@keyframes y{day}{{0%,{p:.1f}%{{opacity:0}}{p + 2:.1f}%,92%{{opacity:1}}97%,100%{{opacity:0}}}}'
            cal += f'<g class="y" style="animation-name:y{day}">' + rect(x, y, 37, 40, mix('#3d3e44', '#8df0f2', hours), 9) + BOLD.path(str(day), x + 18.5, y + 26, 17, '#0b0b0c' if hours > .42 else '#fff', '', .5) + '</g>'
    w, h = 980, 549
    card('legio', 'Legio: all your games, each with its own settings', f'''
.y{{animation:y1 {T}s linear -4s infinite}}{css}.fl{{animation:fl 7s ease-in-out infinite}}@keyframes fl{{50%{{translate:0 -14px}}}}.gl{{translate:-700px 0;animation:gl 7s ease-in-out infinite}}@keyframes gl{{0%,45%{{translate:-700px 0}}75%,100%{{translate:900px 0}}}}''',
        f'<image width="1600" height="760" href="{metal}"/><linearGradient id="k"><stop stop-opacity=".25"/><stop offset=".62" stop-opacity=".1"/><stop offset="1" stop-opacity=".35"/></linearGradient>' + rect(0, 0, 1600, 760, 'url(#k)')
        + '<radialGradient id="v" cx="1330" cy="560" r="380" gradientUnits="userSpaceOnUse" gradientTransform="translate(0 200) scale(1 .64)"><stop stop-opacity=".85"/><stop offset="1" stop-opacity="0"/></radialGradient>' + rect(900, 240, 700, 520, 'url(#v)')
        + f'<g transform="translate(1120 -6) scale(.345)"><clipPath id="h"><path clip-rule="evenodd" d="{helmet}"/></clipPath><path fill="#fff" fill-rule="evenodd" d="{helmet}"/><g clip-path="url(#h)"><path class="gl" fill="#8fa3bd" opacity=".55" d="M300 0h190L190 1280H0z"/></g></g>'
        + DISP.path('Legio', 1144, 540, 156) + BODY.path('All your games, each', 1148, 620, 42, CREAM) + BODY.path('with its own settings', 1148, 672, 42, CREAM)
        + shade(48, 105, w, h) + window('w', 48, 105, w, h, shot('legio.png', (0, 0, 1907, 1067), (1400, 783), 88))
        + f'<g transform="translate(716 286) rotate(-4)"><g class="fl">{shade(0, 0, 360, 420)}{cal}</g></g>')

def taxchess():
    k = .8; bx, by, q = 480 + 213 * k, 30 + 86 * k, 91 * k; dark, pale = '#4f78a5', '#e8e6d1'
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
    note = rect(0, 0, 296, 270, '#1d1d1d', 18, f'stroke="{LINE}" stroke-width="2"') + BOLD.path('The Opera Game', 24, 48, 27, '#fff') + BODY.path('Morphy, Paris 1858', 24, 80, 21, '#b5b0a4')
    for n, (no, mv) in enumerate([('16.', 'Qb8+'), ('', 'Nxb8'), ('17.', 'Rd8#')]):
        y = 104 + n * 50; text = lambda a, b: BOLD.path(no, 32, y + 31, 24, a) + BOLD.path(mv, 84, y + 31, 26, b)
        note += text('#8f8a80', '#fff') + f'<g class="h{n + 1}">' + rect(16, y, 264, 44, GOLD, 9) + text(JET, JET) + '</g>'
    v = lambda a, b: f'translate:{sq(b)[0] - sq(a)[0]:.1f}px {sq(b)[1] - sq(a)[1]:.1f}px'
    Q, N, R, E = v('b3', 'b8'), v('d7', 'b8'), v('d1', 'd8'), 'animation-timing-function:ease-in-out'
    icon = re.sub(r'<style>.*?</style>|<!--.*?-->', '', read('taxchess-icon.svg'), flags=re.S).replace('<svg ', '<svg width="132" height="132" ', 1)
    defs = ''.join(f'<g id="{p}">{body(p)}</g>' for p in ['wK', 'wQ', 'wR', 'wB', 'wN', 'wP', 'bK', 'bQ', 'bR', 'bB', 'bN', 'bP'])
    tile = '<pattern id="t" width="280" height="280" patternUnits="userSpaceOnUse" patternTransform="translate(-40 20) rotate(-10)"><path fill="#eab51c" d="M0 0h140v140H0zM140 140h140v140H140z"/></pattern>' + rect(0, 0, 1600, 760, '#f9c82f') + rect(0, 0, 1600, 760, 'url(#t)')
    stand = lambda p, x, s, cls='': f'<ellipse cx="{x + 22.5 * s:.0f}" cy="736" rx="{15 * s:.0f}" ry="{2.6 * s:.0f}" fill="#8a6200" opacity=".45"/><g class="{cls}"><use href="#{p}" transform="translate({x} {738 - 40 * s:.0f}) scale({s})"/></g>'
    row = stand('bR', -34, 4.4) + stand('wQ', 66, 4.9) + stand('bP', 208, 3.9) + stand('wN', 306, 5.2, 'n') + stand('bK', 462, 4.9)
    card('taxchess', 'TaxChess: chess with friends, right in the browser', f'''
.pq,.pn,.pr,.h1,.h2,.h3,.km{{animation:pq 11s linear infinite}}.pn{{animation-name:pn}}.pr{{animation-name:pr}}
.h1{{animation-name:h1}}.h2{{animation-name:h2}}.h3{{animation-name:h3}}.km{{animation-name:km}}.h1,.h2,.h3,.km{{opacity:0}}
@keyframes pq{{0%,14%{{translate:0 0;opacity:1;{E}}}19%,34%{{{Q};opacity:1}}35%,96%{{{Q};opacity:0}}96.1%{{translate:0 0;opacity:0}}100%{{translate:0 0;opacity:1}}}}
@keyframes pn{{0%,30%{{translate:0 0;opacity:1;{E}}}35%,92%{{{N};opacity:1}}95%{{{N};opacity:0}}96%{{translate:0 0;opacity:0}}100%{{translate:0 0;opacity:1}}}}
@keyframes pr{{0%,48%{{translate:0 0;opacity:1;{E}}}54%,92%{{{R};opacity:1}}95%{{{R};opacity:0}}96%{{translate:0 0;opacity:0}}100%{{translate:0 0;opacity:1}}}}
@keyframes h1{{0%,14%{{opacity:0}}15%,30%{{opacity:1}}31%,100%{{opacity:0}}}}@keyframes h2{{0%,30%{{opacity:0}}31%,48%{{opacity:1}}49%,100%{{opacity:0}}}}
@keyframes h3{{0%,48%{{opacity:0}}49%,92%{{opacity:1}}95%,100%{{opacity:0}}}}@keyframes km{{0%,54%{{opacity:0}}57%{{opacity:1}}62%{{opacity:.5}}67%,92%{{opacity:1}}95%,100%{{opacity:0}}}}
.n{{animation:n 5s infinite}}@keyframes n{{0%,60%,82%,100%{{translate:0 0}}71%{{translate:0 -46px}}}}.fl{{animation:fl 7s ease-in-out infinite}}@keyframes fl{{50%{{translate:0 -12px}}}}''',
        '<!-- Chess pieces: cburnett set by Colin M.L. Burnett, GPL-2.0-or-later, from github.com/lichess-org/lila --><defs>' + defs + '</defs>' + tile
        + title(72, icon.replace('</svg>', '<rect x="1" y="1" width="62" height="62" rx="14" fill="none" stroke="#141414" stroke-width="2"/></svg>'), 'TaxChess', 'Chess with friends,', 'right in the browser', JET, '#2c2204') + row
        + shade(625, 30, 1003, 720) + window('w', 625, 30, 1003.2, 720, shot('taxchess.png', (181, 0, 1435, 900), (1254, 900), 88)) + board
        + f'<g transform="translate(1272 222) rotate(3)"><g class="fl">{shade(0, 0, 296, 270)}{note}</g></g>')

def requiem():
    # A little game with Sharkle is played, and the shortcut keeps the moment that just happened.
    X, Y, P, GW, GH, T = 760, 78, 7, 112, 52, 9; far, land = Grid(), Grid(); rnd = random.Random(8)
    water = ''.join(rect(0, y, GW, h, c) for y, h, c in [(0, 9, '#2b62b8'), (9, 11, '#214f9c'), (20, 12, '#1a3f82'), (32, 20, '#143268')]) + ''.join(f'<path fill="#fff" opacity=".07" d="M{x} 0h9l-18 52h-13z"/>' for x in (22, 50, 88))
    for x in range(GW * 2):
        q = x % GW // 3 * 3; h = 42 - round(6 * math.sin(q / GW * 2 * math.pi) + 3 * math.sin(q / GW * 6 * math.pi)); far.box(x, h, 1, 14, '#0f2852')
    for x in range(GW + 28):
        for y in range(46, GH): land[x, y] = '#f0d79a' if y < 47 else '#dcbc78' if (x % 28 // 4 + y) % 3 else '#cda967'
        if x % 28 in (3, 17): land.box(x, 38 if x % 28 == 3 else 41, 2, 8, '#3fa06a'); land.box(x + 2, 40 if x % 28 == 3 else 43, 1, 2, '#58c184')
        if x % 28 == 10: land.art(x, 42, ['p.p.p', 'ppp.p', '.pppp', '..p..'], {'p': '#ff6f91'})
    crown = art(['o...o...o', 'gg.ggg.gg', 'ggggRgggg', 'ddddddddd'], {'o': '#fff3a8', 'g': '#f0c02f', 'R': '#e0483c', 'd': '#a8761a'})
    fish = art(['.oo..o', 'ooooo.', '.oo..o'], {'o': '#ffb04a'})
    burst = ''.join(rect(a, b, 1, 1, c) for a, b, c in [(-9, 0, '#fff3a8'), (9, 0, '#fff3a8'), (0, -8, '#fff'), (-6, -6, '#f0c02f'), (6, -6, '#f0c02f'), (-7, 5, '#fff'), (7, 5, '#fff'), (0, 8, '#f0c02f')])
    bubbles = ''.join(f'<rect class="bo" style="animation-delay:-{n * .7:.1f}s" x="{12 + n * 23}" y="46" width="{1 + n % 2}" height="{1 + n % 2}" fill="#cfeaff"/>' for n in range(5))
    game = water + f'<g class="fa">{far.out()}</g>{bubbles}<g class="la">{land.out()}</g><g class="fi">{fish}</g><g class="fi f2">{fish}</g><g class="cr">{crown}</g><g transform="translate(36 28)"><g class="ju">{sharkle(BRIGHT)}<g class="won" transform="translate(1 -8)">{crown}</g></g></g><g transform="translate(46 20)"><g class="bu">{burst}</g></g>'
    ty = Y + GH * P + 40; n = 66; hs = [10 + 26 * abs(math.sin(i * .9) * math.sin(i * .37 + 1)) + rnd.random() * 10 for i in range(n)]
    ticks = lambda c: ''.join(rect(X + i * 12, ty + 26 - v, 6, v * 2, c, 3) for i, v in enumerate(hs))
    W2 = GW * P; body = f'<clipPath id="g"><rect width="{GW}" height="{GH}" rx="2.6"/></clipPath>' + shade(X, Y, W2, GH * P, 18) + pixels(P, X, Y, f'<g clip-path="url(#g)">{game}<rect class="fl" width="{GW}" height="{GH}" fill="#fff"/></g>')
    body += f'<rect x="{X}" y="{Y}" width="{W2}" height="{GH * P}" rx="18" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="3"/>' + rect(X + 20, Y + 20, 104, 42, '#101010', 21, 'opacity=".82"') + f'<circle class="rec" cx="{X + 44}" cy="{Y + 41}" r="9" fill="#ff3b30"/>' + BOLD.path('REC', X + 62, Y + 50, 25, '#fff')
    body += ticks('#5b5862') + f'<clipPath id="k"><rect x="{X + 300}" y="{ty - 30}" width="{W2 - 300}" height="112"/></clipPath><g class="sv"><g clip-path="url(#k)">{ticks("#ff5a4f")}</g><rect x="{X + 292}" y="{ty - 20}" width="{W2 - 286}" height="92" rx="16" fill="#ff3b30" fill-opacity=".12" stroke="#ff5a4f" stroke-width="4"/></g>'
    ky = ty + 104
    def key(x, w, t): return rect(x, ky + 8, w, 72, '#050505', 15) + f'<g class="k">{rect(x, ky, w, 72, "#34313b", 15, "stroke=%s#6b6675%s stroke-width=%s2%s" % ((chr(34),) * 4))}{BOLD.path(t, x + w / 2, ky + 47, 31, CREAM, "", .5)}</g>'
    body += key(X, 100, 'Alt') + BOLD.path('+', X + 119, ky + 47, 31, '#a7a1b0', '', .5) + key(X + 138, 112, 'F10')
    body += f'<g class="ok">{rect(X + 292, ky, 252, 72, "#fff", 15)}<path d="M{X + 316} {ky + 37}l11 11 21-23" fill="none" stroke="{JET}" stroke-width="5.500" stroke-linecap="round" stroke-linejoin="round"/>{BOLD.path("Clip saved", X + 366, ky + 47, 31, JET)}</g>'
    mark = ''.join(re.findall(r'<path id="hold"[^>]*/>|<circle[^>]*/>', read('requiem-icon.svg')))
    rings = ''.join(f'<circle class="ri" style="animation-delay:-{i * 1.6}s" cx="148" cy="158" r="60"/>' for i in range(5))
    card('requiem', 'Requiem: save the last minutes of your game. Coming soon.', f'''{SWIM}
.ri{{fill:none;stroke:#ff3b30;stroke-width:3;transform-origin:148px 158px;animation:ri 8s linear infinite}}@keyframes ri{{0%{{transform:scale(1);opacity:.75}}100%{{transform:scale(11);opacity:0}}}}
.fa{{animation:fa 36s linear infinite}}@keyframes fa{{to{{translate:-{GW}px 0}}}}
.la{{animation:la 2.4s steps(28) infinite}}@keyframes la{{to{{translate:-28px 0}}}}
.bo{{animation:bo 3.500s steps(22) infinite}}@keyframes bo{{to{{translate:-26px -48px}}}}
.fi{{translate:-20px 0;animation:fi 6s linear infinite}}.f2{{animation-duration:8.500s;animation-delay:-3s;animation-name:f2}}@keyframes fi{{0%{{translate:120px 12px}}100%{{translate:-12px 15px}}}}@keyframes f2{{0%{{translate:120px 37px}}100%{{translate:-12px 34px}}}}
.cr{{translate:140px 14px;animation:cr {T}s linear infinite}}@keyframes cr{{0%,20%{{translate:130px 14px;opacity:1}}42%{{translate:42px 14px;opacity:1}}42.1%,100%{{translate:42px 14px;opacity:0}}}}
.won{{opacity:0;animation:won {T}s steps(1) infinite}}@keyframes won{{0%{{opacity:0}}42%{{opacity:1}}97%{{opacity:0}}}}
.ju{{animation:ju {T}s ease-in-out infinite}}@keyframes ju{{0%{{translate:0 0}}15%{{translate:0 6px}}42%{{translate:0 -8px}}60%{{translate:0 2px}}80%{{translate:0 -3px}}100%{{translate:0 0}}}}
.bu{{opacity:0;animation:bu {T}s linear infinite}}@keyframes bu{{0%,41.9%{{opacity:0;transform:scale(.3)}}42%{{opacity:1;transform:scale(.4)}}50%{{opacity:0;transform:scale(1.6)}}100%{{opacity:0}}}}
.rec{{animation:rec 1.2s steps(1) infinite}}@keyframes rec{{50%{{opacity:.25}}}}
.fl{{opacity:0;animation:fl {T}s linear infinite}}@keyframes fl{{0%,53%{{opacity:0}}54%{{opacity:.6}}59%,100%{{opacity:0}}}}
.k{{animation:k {T}s linear infinite}}@keyframes k{{0%,50.5%,57%,100%{{translate:0 0}}52%,55%{{translate:0 8px}}}}
.sv,.ok{{animation:sv {T}s linear infinite}}.ok{{animation-name:ok}}
@keyframes sv{{0%,54%{{opacity:0}}57%,92%{{opacity:1}}96%,100%{{opacity:0}}}}@keyframes ok{{0%,58%{{opacity:0;translate:-24px 0}}61%,92%{{opacity:1;translate:0 0}}96%,100%{{opacity:0;translate:0 0}}}}''',
        '<radialGradient id="b" cx=".1" cy=".2" r="1.1"><stop stop-color="#4a1220"/><stop offset=".5" stop-color="#1d1219"/><stop offset="1" stop-color="#121116"/></radialGradient>' + rect(0, 0, 1600, 760, 'url(#b)') + rings + body
        + title(72, rect(0, 0, 132, 132, '#000', 30, 'stroke="#5a3a40" stroke-width="2"') + f'<g fill="#fff" transform="translate(27 27) scale(1.22)">{mark.replace("<circle ", "<circle fill=%s#ff3b30%s " % ((chr(34),) * 2))}</g>', 'Requiem', 'Save the last minutes', 'of your game', CREAM, CREAM)
        + rect(72, 556, 216, 58, '#ff3b30', 29) + BOLD.path('Coming soon', 180, 595, 29, '#fff', '', .5))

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
