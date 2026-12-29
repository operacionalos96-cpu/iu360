# -*- coding: utf-8 -*-
"""Gera a página de cobrança a partir da página de franquias (a nova, refeita do zero).

    fonte:  franquias/index.html   (sistema visual, formulário, script)
    saída:  cobranca/index.html    (copy e desenhos próprios de cobrança, bancos e financeiras)

O que muda de uma para a outra está todo neste arquivo: textos, três desenhos (cena do discador,
fila do discador, canal ideal), o gráfico por carteira e o passo 3 de "Como funciona".
Depois de mexer no visual da página de franquias, rode de novo:

    python ferramentas/gerar-cobranca.py

Fatos da copy: só os da página de cobrança anterior (git) e da apresentação 2026.
"""
import io, math, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = io.open(os.path.join(BASE, 'franquias', 'index.html'), encoding='utf-8').read()

A = math.cos(math.radians(30)); B = .5
MAT = '.866 .5 -.866 .5'
PL = 'matrix(.866 .5 0 1 0 0)'
OR, OR2, OR3 = '#F29300', '#DB8500', '#BF7400'


def f(v):
    s = '%.1f' % v
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


class Iso:
    def __init__(self, s):
        self.s = s

    def p(self, x, y, z=0):
        return ((x - y) * A * self.s, (x + y) * B * self.s - z * self.s)

    def poly(self, pts, fill):
        d = 'L'.join(f(a) + ' ' + f(b) for a, b in (self.p(*q) for q in pts))
        return '<path d="M%sZ" fill="%s"/>' % (d, fill)

    def prism(self, x0, y0, x1, y1, z0, z1, top, left, right):
        return (self.poly([(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)], left)
                + self.poly([(x1, y0, z1), (x1, y1, z1), (x1, y1, z0), (x1, y0, z0)], right)
                + self.poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top))


def pct(v, lo, size):
    return '%.1f%%' % ((v - lo) / size * 100)


def rep(a, b, n=1):
    global h
    assert h.count(a) == n, 'esperava %d, achou %d: %s' % (n, h.count(a), a[:80])
    h = h.replace(a, b)


def sub(pat, new, n=1):
    global h
    h, k = re.subn(pat, lambda m: new, h, flags=re.S)
    assert k == n, 'esperava %d, achou %d: %s' % (n, k, pat[:80])


# ---------------------------------------------------------------- pessoa, órbita e mostrador (iguais aos da página de franquias)
PAWN = ('<path d="M-17-13C-17-30-25-40-24-54C-23-66-12-73 0-73C12-73 23-66 24-54C25-40 17-30 17-13A17 7.5 0 0 1-17-13Z" fill="%s"/>'
        '<path d="M0-73C12-73 23-66 24-54C25-40 17-30 17-13A17 7.5 0 0 1 0-5.5Z" fill="#000" fill-opacity=".15"/>'
        '<path d="M-24-54C-23-66-12-73 0-73C-9-71-17-65-18-54C-19-44-14-34-13-22C-15-34-25-42-24-54Z" fill="#fff" fill-opacity=".2"/>'
        '<ellipse cy="-70.5" rx="9" ry="3.6" fill="#000" fill-opacity=".16"/>'
        '<circle cy="-91" r="14.5" fill="%s"/><path d="M0-105.5a14.5 14.5 0 0 1 0 29Z" fill="#000" fill-opacity=".12"/>'
        '<ellipse cx="-5.5" cy="-97" rx="4.6" ry="3" transform="rotate(-32 -5.5 -97)" fill="#fff" fill-opacity=".3"/>')
ORB_B = '<g transform="translate(0 -50) rotate(-22)"><path d="M-37 0A37 12.5 0 0 1 37 0" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/></g>'
ORB_F = ('<g transform="translate(0 -50) rotate(-22)"><path d="M-37 0A37 12.5 0 0 0 37 0" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>'
         '<circle cx="21" cy="10.3" r="4.6" fill="%s"/></g>')
CHECK = '<path d="m-7 0 5 5 9-10" fill="none" stroke="%s" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'
XIS = '<path d="m-5.500-5.500 11 11m0-11-11 11" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>'.replace('5.500', '5.5')


def pawn(x, y, body, head, sh='.16', orb=None):
    return ('<g transform="translate(%s %s)"><ellipse cy="-12" rx="27" ry="12" fill="#000" fill-opacity="%s"/>' % (f(x), f(y), sh)
            + (ORB_B % orb if orb else '') + PAWN % (body, head) + (ORB_F % (orb, orb) if orb else '') + '</g>')


def dial360(rad, hh, top, side, dark):
    rx, ry = rad * 1.2247, rad * .7071
    t = ''
    for k in range(24):
        a = math.radians(k * 15)
        r0 = rad * (.66 if k % 6 == 0 else .76)
        t += '<path d="M%s %sL%s %s" stroke="%s" stroke-width="%s"/>' % (
            f(r0 * math.cos(a)), f(r0 * math.sin(a)), f(rad * .88 * math.cos(a)), f(rad * .88 * math.sin(a)),
            OR if k % 6 == 0 else '#fff', '2.4' if k % 6 == 0 else '1.4')
    return ('<path d="M%s %sV0A%s %s 0 0 0 %s 0V%sZ" fill="%s"/><path d="M0 %sV%sA%s %s 0 0 0 %s 0V%sZ" fill="%s"/>'
            % (f(-rx), f(-hh), f(rx), f(ry), f(rx), f(-hh), side, f(-hh), f(ry), f(rx), f(ry), f(rx), f(-hh), dark)
            + '<ellipse cy="%s" rx="%s" ry="%s" fill="%s"/>' % (f(-hh), f(rx), f(ry), top)
            + '<g transform="translate(0 %s) matrix(%s 0 0)" fill="none" stroke-linecap="round" opacity=".8">%s</g>' % (f(-hh), MAT, t))


def fone(c, k=1.0, cx=0.0, cy=0.0):
    """Telefone (gancho): um arco grosso com as duas pontas mais largas."""
    def q(v, o): return f(v * k + o)
    return ('<path d="M%s %sQ%s %s %s %s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"/>'
            '<circle cx="%s" cy="%s" r="%s" fill="%s"/><circle cx="%s" cy="%s" r="%s" fill="%s"/>'
            % (q(-6, cx), q(-6.5, cy), q(-6, cx), q(6, cy), q(6.5, cx), q(6, cy), c, f(3.6 * k),
               q(-6, cx), q(-6, cy), f(3.1 * k), c, q(6, cx), q(6, cy), f(3.1 * k), c))


# ---------------------------------------------------------------- 2. da base defasada à base atualizada, e a ligação chega em quem atende
def cena_base():
    vb = (0, -45, 620, 620)
    ox, oy, W, H = 50, 30, 180, 214
    xr = 290                                   # onde começa a base atualizada, no plano do desenho

    def tela(x, y):                            # ponto do plano em pé -> ponto da tela
        return (ox + .866 * x, oy + .5 * x + y)

    def placa(x0, fundo, frente):
        g = ''
        for t in (10, 6.5, 3):
            g += '<rect x="%d" width="%d" height="%d" rx="18" transform="translate(%s %s)" fill="%s"/>' % (x0, W, H, f(t), f(-1.08 * t), fundo)
        return g + '<rect x="%d" width="%d" height="%d" rx="18" fill="%s"/>' % (x0, W, H, frente)

    def numero(x0, y, cor):                    # o número, no formato (••) ••••-••••
        g = ''
        for dx in (46, 53, 64, 71, 78, 85, 102, 109, 116, 123):
            g += '<circle cx="%d" cy="%d" r="2.4" fill="%s"/>' % (x0 + dx, y, cor)
        return g + '<rect x="%d" y="%s" width="6" height="2.4" rx="1.2" fill="%s"/>' % (x0 + 90, f(y - 1.2), cor)

    o = []
    # sombra das duas placas no chão
    for x0 in (0, xr):
        a, b = tela(x0, H), tela(x0 + W, H)
        o.append('<path d="M%s %sL%s %sL%s %sL%s %sZ" fill="#000" fill-opacity=".2"/>' % (
            f(a[0]), f(a[1]), f(b[0]), f(b[1]), f(b[0] - 35), f(b[1] + 20), f(a[0] - 35), f(a[1] + 20)))
    o.append('<g transform="translate(%d %d) %s">' % (ox, oy, PL))
    # base defasada
    o.append(placa(0, '#2C2C2C', '#525252') + '<rect x="14" y="15" width="58" height="7" rx="3.5" fill="#fff" fill-opacity=".3"/>')
    for k in range(4):
        y = 34 + k * 44
        o.append('<rect x="10" y="%d" width="160" height="36" rx="10" fill="#fff" fill-opacity=".12"/><circle cx="28" cy="%d" r="10" fill="#fff" fill-opacity=".2"/>%s%s'
                 % (y, y + 18, fone('#ABABAB', .58, 28, y + 18), numero(0, y + 18, '#ABABAB')))
        o.append('<g class="ua" style="--i:%d"><path d="M42 %dH128" stroke="%s" stroke-width="2.4" stroke-linecap="round"/>'
                 '<g transform="translate(152 %d)"><circle r="10" fill="#2C2C2C"/><path d="m-3.6-3.6 7.2 7.2m0-7.2-7.2 7.2" fill="none" stroke="#ABABAB" stroke-width="2.4" stroke-linecap="round"/></g></g>'
                 % (k, y + 18, OR, y + 18))
    # a atualização, no meio
    o.append('<g class="ua" style="--i:5" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M192 107H207M263 107H278M271 100l7 7-7 7" stroke="%s" stroke-width="4"/>'
             '<circle cx="235" cy="107" r="23" fill="#2C2C2C" stroke="%s" stroke-width="3"/>'
             '<path d="M244 101A11 11 0 1 0 246 110M245 93v8h-8" stroke="#fff" stroke-width="3"/></g>' % (OR, OR))
    # base atualizada
    o.append('<g class="ua" style="--i:6">' + placa(xr, '#BDBDBD', '#fff')
             + '<rect x="%d" y="15" width="58" height="7" rx="3.5" fill="%s"/><rect x="%d" y="15" width="30" height="7" rx="3.5" fill="#DCDCDC"/></g>' % (xr + 14, OR, xr + 78))
    for k in range(4):
        y = 34 + k * 44
        o.append('<g class="ua" style="--i:%d"><rect x="%d" y="%d" width="160" height="36" rx="10" fill="#F4F4F4"/><circle cx="%d" cy="%d" r="10" fill="#3F3F3F"/>%s%s'
                 '<g transform="translate(%d %d)"><circle r="10" fill="%s"/><path d="m-4.5 0 3.2 3.2 6-6.6" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g></g>'
                 % (7 + k, xr + 10, y, xr + 28, y + 18, fone('#fff', .58, xr + 28, y + 18), numero(xr, y + 18, '#3F3F3F'), xr + 152, y + 18, OR))
    o.append('</g>')
    # a ligação sai da base atualizada e chega em quem atende
    px_, py_ = 556, 492
    o.append('<g class="ua" style="--i:12"><path d="M474 322C500 292 532 304 %d %d" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 9"/>'
             '<g transform="translate(470 326)"><circle r="16" fill="%s"/>%s</g></g>' % (px_ - 10, py_ - 148, OR, OR, fone('#fff')))
    o.append(pawn(px_, py_, OR, OR, sh='.3', orb='#fff'))
    o.append('<g class="ua" style="--i:13" transform="translate(%d %d)"><circle r="16" fill="#fff"/>%s</g>' % (px_, py_ - 131, CHECK % '#3F3F3F'))
    svg = '<svg viewBox="%d %d %d %d" aria-hidden="true" focusable="false">%s</svg>' % (vb + (''.join(o),))
    c1, c2 = tela(4, 0), tela(xr + 4, 0)                 # as etiquetas saem do canto alto de cada placa, sem cobrir o desenho
    chips = ('<span class="sb-c d ua" style="--i:4;left:%s;top:%s">Base defasada</span>' % (pct(c1[0], vb[0], vb[2]), pct(c1[1] - 10, vb[1], vb[3]))
             + '<span class="sb-c ua" style="--i:11;left:%s;top:%s">Base atualizada</span>' % (pct(c2[0], vb[0], vb[2]), pct(c2[1] - 10, vb[1], vb[3]))
             + '<span class="sb-c q ua" style="--i:14;left:%s;top:%s">Quem atende</span>' % (pct(px_, vb[0], vb[2]), pct(py_ + 12, vb[1], vb[3])))
    return svg + chips


# ---------------------------------------------------------------- 3.1 a fila do discador, com os números atualizados e os bloqueados
def fila():
    vb = (75, 14, 400, 456)
    ox, oy = 120, 39
    o = ['<rect x="-62" y="-62" width="124" height="124" rx="16" transform="translate(0 8) matrix(%s 190 372)" fill="#CDCDCD"/>'
         '<rect x="-62" y="-62" width="124" height="124" rx="16" transform="matrix(%s 190 372)" fill="#fff"/>'
         '<ellipse cx="200" cy="376" rx="70" ry="26" fill="#000" fill-opacity=".08"/>' % (MAT, MAT)]
    o.append('<g transform="translate(%d %d)">' % (ox, oy))
    for t in (14, 9.5, 5):
        o.append('<rect width="150" height="284" rx="22" transform="translate(%s %s) %s" fill="#262626"/>' % (f(.866 * t), f(-.5 * t), PL))
    o.append('<g transform="%s"><rect width="150" height="284" rx="22" fill="#3F3F3F"/><rect x="9" y="10" width="132" height="264" rx="15" fill="#606060"/>'
             '<rect x="20" y="26" width="46" height="7" rx="3.5" fill="%s"/><rect x="72" y="26" width="30" height="7" rx="3.5" fill="#fff" fill-opacity=".3"/>' % (PL, OR))
    ok = [1, 1, 0, 1, 0]
    for k, s in enumerate(ok):
        y = 50 + k * 44
        row = '<g class="nw" style="--i:%d">' % k
        if s:
            row += ('<rect x="18" y="%d" width="114" height="36" rx="10" fill="#fff"/><circle cx="36" cy="%d" r="10" fill="#DCDCDC"/>'
                    '<rect x="52" y="%d" width="38" height="6" rx="3" fill="#606060"/><rect x="52" y="%d" width="26" height="5" rx="2.5" fill="#ABABAB"/>'
                    '<g transform="translate(114 %d)"><circle r="10" fill="%s"/><path d="m-4.500 0 3.200 3.200 6-6.600" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></g>'
                    % (y, y + 18, y + 10, y + 21, y + 18, OR))
        else:
            row += ('<rect x="18" y="%d" width="114" height="36" rx="10" fill="#fff" fill-opacity=".26"/><circle cx="36" cy="%d" r="10" fill="#fff" fill-opacity=".3"/>'
                    '<rect x="52" y="%d" width="38" height="6" rx="3" fill="#fff" fill-opacity=".42"/><rect x="52" y="%d" width="26" height="5" rx="2.5" fill="#fff" fill-opacity=".3"/>'
                    '<g transform="translate(114 %d)"><circle r="10" fill="#3F3F3F"/><path d="m-3.600-3.600 7.200 7.200m0-7.200-7.200 7.200" fill="none" stroke="#fff" stroke-width="2.400" stroke-linecap="round"/></g>'
                    % (y, y + 18, y + 10, y + 21, y + 18))
        o.append(row + '</g>')
    o.append('</g></g>')
    chips = ''
    for n, (k, cls, txt) in enumerate(((0, ' o', 'Atualizado'), (2, '', 'Óbito'), (4, '', 'Terceiro'))):
        y = oy + 75 + 50 + k * 44 + 18 - 3
        o.append('<path d="M266 %dh10" stroke="#ABABAB" stroke-width="1.500" stroke-linecap="round"/>' % y)
        chips += '<span class="qc%s" style="--i:%d;left:%s;top:%s">%s</span>' % (cls, n, pct(281, vb[0], vb[2]), pct(y, vb[1], vb[3]), txt)
    svg = ''.join(o)
    for a_, b_ in (('4.500', '4.5'), ('3.200', '3.2'), ('6.600', '6.6'), ('2.600', '2.6'), ('3.600', '3.6'), ('7.200', '7.2'), ('2.400', '2.4'), ('1.500', '1.5')):
        svg = svg.replace(a_, b_)
    return '<div class="lk"><div class="lk-i fq"><svg viewBox="%d %d %d %d" aria-hidden="true" focusable="false">%s</svg>%s</div></div>' % (vb + (svg, chips))


# ---------------------------------------------------------------- 3.2 o canal ideal de cada cliente
def canais():
    vb = (-312, -262, 624, 466)
    R2 = math.sqrt(2)

    def on(rad, t):
        return (rad * R2 * A * 100 * math.cos(math.radians(t)), rad * R2 * B * 100 * math.sin(math.radians(t)))

    def card(X, Y, face, side, icon):
        g = '<ellipse cx="%s" cy="%s" rx="42" ry="17" fill="#000" fill-opacity=".08"/><g transform="translate(%s %s)">' % (f(X + 8), f(Y + 5), f(X - 28), f(Y - 84))
        for t in (9, 4.5):
            g += '<rect width="64" height="64" rx="16" transform="translate(%s %s) %s" fill="%s"/>' % (f(.866 * t), f(-.5 * t), PL, side)
        return g + '<g transform="%s"><rect width="64" height="64" rx="16" fill="%s"/>%s</g></g>' % (PL, face, icon)

    balao = 'M16 16h32a6 6 0 0 1 6 6v16a6 6 0 0 1-6 6H31l-10 8v-8h-5a6 6 0 0 1-6-6V22a6 6 0 0 1 6-6Z'
    G, GF, GS = '#8A8A8A', '#E6E6E6', '#C2C2C2'
    ic = {
        'tel': fone(G, 2.0, 32, 32),
        'sms': '<path d="%s" fill="%s"/><circle cx="22" cy="30" r="3" fill="%s"/><circle cx="32" cy="30" r="3" fill="%s"/><circle cx="42" cy="30" r="3" fill="%s"/>' % (balao, G, GF, GF, GF),
        'mail': '<rect x="11" y="17" width="42" height="30" rx="6" fill="%s"/><path d="m16 23 16 12 16-12" fill="none" stroke="%s" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>' % (G, GF),
        'app': '<path d="%s" fill="#fff"/>%s' % (balao, fone(OR, 1.25, 32, 30)),
    }
    r1, r2 = .95, 1.65
    pos = [('tel', on(r2, 215)), ('mail', on(r2, 325)), ('sms', on(r2, 145)), ('app', on(r2, 35))]
    o = ['<path d="M-300 0A300 173 0 0 0 300 0V16A300 173 0 0 1-300 16Z" fill="#CDCDCD"/><ellipse rx="300" ry="173" fill="#fff"/>',
         '<ellipse class="rg" style="--i:0" rx="%s" ry="%s" fill="rgba(242,147,0,.14)" stroke="%s" stroke-width="2" vector-effect="non-scaling-stroke"/>' % (f(r1 * R2 * A * 100), f(r1 * R2 * B * 100), OR),
         '<ellipse class="rg" style="--i:1" rx="%s" ry="%s" fill="none" stroke="#DCDCDC" stroke-width="2" vector-effect="non-scaling-stroke"/>' % (f(r2 * R2 * A * 100), f(r2 * R2 * B * 100))]
    for k, (X, Y) in pos:
        if k == 'app':
            o.append('<path d="M0 0L%s %s" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>' % (f(X), f(Y), OR))
        else:
            o.append('<path d="M0 0L%s %s" stroke="#C2C2C2" stroke-width="2" stroke-linecap="round" stroke-dasharray="1 8"/>' % (f(X), f(Y)))
    things = [('c', (0, 0))] + pos
    chip = None
    for k, (X, Y) in sorted(things, key=lambda t: t[1][1]):
        if k == 'c':
            o.append(dial360(44, 30, '#606060', '#3F3F3F', '#2C2C2C') + pawn(0, -18, OR, OR, '.3', '#3F3F3F'))
        elif k == 'app':
            o.append('<g class="nw" style="--i:0">' + card(X, Y, OR, OR3, ic[k])
                     + '<g transform="translate(%s %s)"><circle r="15" fill="#3F3F3F"/>%s</g></g>' % (f(X + 32), f(Y - 56), CHECK % '#fff'))
            chip = (X, Y - 92)
        else:
            o.append(card(X, Y, GF, GS, ic[k]))
    svg = '<svg viewBox="%d %d %d %d" aria-hidden="true" focusable="false">%s</svg>' % (vb + (''.join(o),))
    c = '<span class="lk-c" style="left:%s;top:%s">Canal ideal</span>' % (pct(chip[0], vb[0], vb[2]), pct(chip[1], vb[1], vb[3]))
    return '<div class="lk"><div class="lk-i">%s%s</div></div>' % (svg, c)


# ---------------------------------------------------------------- 10.3 o especialista apresenta o resultado do teste
def passo3():
    base = ('<rect x="-70" y="-70" width="140" height="140" rx="16" transform="translate(0 7) matrix(%s 150 186)" fill="#DCDCDC"/>'
            '<rect x="-70" y="-70" width="140" height="140" rx="16" transform="matrix(%s 150 186)" fill="#F4F4F4"/>') % (MAT, MAT)
    I = Iso(27)
    g = '<g transform="translate(150 226)">' + I.prism(-1.55, -.62, 1.55, .62, -.16, 0, '#fff', '#DCDCDC', '#CBCBCB')
    for x, z, cols in ((-1, .7, ('#DCDCDC', '#C2C2C2', '#ABABAB')), (0, 1.15, ('#DCDCDC', '#C2C2C2', '#ABABAB')), (1, 1.95, (OR, OR2, OR3))):
        g += I.prism(x - .3, -.3, x + .3, .3, 0, z, *cols)
    g += '</g>'
    c = (base + pawn(90, 200, '#3F3F3F', '#606060') + pawn(214, 200, OR, OR, '.16', '#3F3F3F') + g
         + '<g transform="translate(150 66)"><rect x="-34" y="-22" width="68" height="40" rx="14" fill="#3F3F3F"/><path d="M-8 17 0 30 8 17Z" fill="#3F3F3F"/>'
           '<circle cx="-14" cy="-2" r="4" fill="#fff"/><circle cy="-2" r="4" fill="#fff"/><circle cx="14" cy="-2" r="4" fill="%s"/></g>' % OR)
    return '<svg viewBox="0 -8 300 274" focusable="false">' + c + '</svg>'


# ================================================================ cabeçalho
TIT = 'IU360 · Teste gratuito em 1% da sua base'
DESC = 'Rodamos atualização cadastral direto da fonte e scores de cobrança em 1% da sua base, sem custo, para você medir o ganho de contato antes de contratar.'
sub(r'<title>.*?</title>', '<title>%s</title>' % TIT)
sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % DESC)
sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % TIT)
sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % DESC)

BTN = 'Quero meu teste gratuito'
rep('Quero meu diagnóstico gratuito', BTN, 6)

# ================================================================ 1. topo
rep('<span class="c-l">Diagnóstico gratuito para franquias e varejo</span><span class="c-s">Diagnóstico gratuito · franquias e varejo</span>',
    '<span class="c-l">Teste gratuito para cobrança, bancos e financeiras</span><span class="c-s">Teste gratuito · cobrança e bancos</span>')
rep('<span data-h="a">Para franquias e varejo</span>', '<span data-h="a">Para cobrança, bancos e financeiras</span>')
H_B = 'Veja quantos contatos da sua base <b>voltam a ser alcançáveis</b>'
H_A = 'Faça um <b>teste gratuito</b> em 1% da sua base'
rep('<h1 data-h="b">Saiba quem são seus <b>clientes mais rentáveis</b> e onde estão os próximos</h1>', '<h1 data-h="b">%s</h1>' % H_B)
rep('<h1 data-h="a">Faça o <b>diagnóstico gratuito</b> da sua base de dados</h1>', '<h1 data-h="a">%s</h1>' % H_A)
rep('<h2 data-h="b">Saiba quem são seus <b>clientes mais rentáveis</b> e onde estão os próximos</h2>', '<h2 data-h="b">%s</h2>' % H_B)
rep('<h2 data-h="a">Faça o <b>diagnóstico gratuito</b> da sua base de dados</h2>', '<h2 data-h="a">%s</h2>' % H_A)
sub(r'<p class="sub" data-h="b">.*?</p>', '<p class="sub" data-h="b">Rodamos atualização cadastral e scores de cobrança em <b>1% da sua base, sem custo</b>, para você medir o ganho antes de contratar.</p>')
sub(r'<p class="sub" data-h="a">.*?</p>', '<p class="sub" data-h="a">Rodamos atualização cadastral e scores de cobrança em 1% da sua base, sem custo, para você medir o <b>ganho de contato</b> antes de contratar.</p>')
rep('<h2 class="card-t">Agende seu diagnóstico gratuito</h2>', '<h2 class="card-t">Peça seu teste gratuito</h2>')
rep('WhatsApp, para agendar sua conversa', 'WhatsApp, para combinar o seu teste')
rep('<option value="varejo" selected>Varejo, Franquias &amp; Agências</option><option value="financeiro">',
    '<option value="varejo">Varejo, Franquias &amp; Agências</option><option value="financeiro" selected>')
rep('Um especialista chama você no WhatsApp para agendar a conversa.', 'Um especialista chama você no WhatsApp para combinar o teste.', 2)
rep('pelo WhatsApp informado para agendar a reunião.', 'pelo WhatsApp informado para combinar o seu teste gratuito.')
rep('<li><b>12</b><span>anos de marketing direcionado por dados</span></li>', '<li><b>90%</b><span>dos e-commerces brasileiros usam nossos dados</span></li>')

# ================================================================ 2. o problema
rep('<h2>Quem trata todo cliente igual <b>gasta verba</b> com quem não compra</h2>',
    '<h2>Quem liga para cadastro desatualizado <b>gasta discagem</b> com quem não atende</h2>')
sub(r'<p class="lead">Sem saber quem compra mais.*?</p>',
    '<p class="lead">Com a base defasada, o discador insiste em números que mudaram, em terceiros e em óbitos, e <b>o contato efetivo não acontece</b>.</p>')
sub(r'aria-label="Desenho ilustrativo: oito pessoas recebem a mesma verba[^"]*"',
    'aria-label="Desenho ilustrativo: à esquerda, a base defasada, com os números riscados. Depois da atualização, a base atualizada, com os números conferidos, e a ligação chega em quem atende."')
sub(r'<div class="sc-i">.*?</span></div>', '<div class="sc-i">%s</div>' % cena_base())
rep('<p class="bud-l">Para onde vai a sua verba</p>', '<p class="bud-l">Para onde vai a sua discagem</p>')
rep('<li><i class="o"></i>Chega em quem compra</li><li><i></i>Fica com quem não compra</li>', '<li><i class="o"></i>Chega em quem atende</li><li><i></i>Cai em número desatualizado</li>')

# ================================================================ 3. o que você enxerga
rep('<h2>Seus dados mostram <b>quem compra mais</b> e onde estão os próximos clientes</h2>',
    '<h2>Seus dados mostram <b>quem atende</b>, por onde falar e quem cobrar primeiro</h2>')
rep('o que a IU360 faz com a base da sua rede.</p>', 'o que a IU360 faz com a base da sua operação.</p>')

m = re.search(r'<figure class="il il1".*?</figure>', h, re.S)
graf = m.group(0)
for a_, b_ in (
    (re.search(r'aria-label="[^"]*"', graf).group(0), 'aria-label="Desenho ilustrativo: gráfico da chance de recuperação por carteira. A Carteira A tem a maior coluna."'),
    ('<p class="il-t">Receita por perfil de cliente</p>', '<p class="il-t">Chance de recuperação por carteira</p>'),
    ('>Perfil A</span><span class="cl b"', '>Carteira A</span><span class="cl b"'),
    ('<span><b>Perfil A</b> é o que mais rende</span>', '<span><b>Carteira A</b> tem a maior chance de recuperação</span>'),
    (re.search(r'<ul class="chips">.*?</ul>', graf, re.S).group(0), ''),
):
    assert graf.count(a_) == 1, a_[:60]
    graf = graf.replace(a_, b_)
assert graf.count('<span class="vh">Perfil </span>') == 3
graf = graf.replace('<span class="vh">Perfil </span>', '<span class="vh">Carteira </span>')

OKC = '<span class="okc%s"><svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="%s"/></svg></span>'
passos = '''<ol class="s3-steps">
        <li class="st on">
          <div class="st-t"><span class="nb" aria-hidden="true">1</span><h3>Números atualizados no discador</h3><p>A IU360 atualiza os cadastros direto da fonte e <b>bloqueia chamadas para óbitos e terceiros</b>.</p></div>
          <figure class="il il4" data-in role="img" aria-label="Desenho ilustrativo: a fila do discador em um celular. Três contatos aparecem com o número atualizado. Dois estão bloqueados: um por óbito e um por ser de terceiro.">
            <div class="il-h"><p class="il-t">A fila do discador</p><em class="tag">Exemplo ilustrativo</em></div>
            %s
            <p class="il-f"><span>%sNúmero atualizado</span><span>%sChamada bloqueada</span></p>
          </figure>
        </li>
        <li class="st">
          <div class="st-t"><span class="nb" aria-hidden="true">2</span><h3>O canal ideal para cada cliente</h3><p>Você descobre <b>o canal ideal de contato</b> de cada cliente e para de insistir onde ele não responde.</p></div>
          <figure class="il il2" data-in role="img" aria-label="Desenho ilustrativo: um cliente no centro e quatro canais de contato em volta: telefone, e-mail, mensagem e aplicativo de conversa. Só um deles, em laranja, está ligado ao cliente: é o canal ideal.">
            <div class="il-h"><p class="il-t">O canal ideal de cada cliente</p><em class="tag">Exemplo ilustrativo</em></div>
            %s
            <p class="il-f">%sO contato segue pelo canal em que o cliente responde</p>
          </figure>
        </li>
        <li class="st">
          <div class="st-t"><span class="nb" aria-hidden="true">3</span><h3>Quem cobrar primeiro</h3><p>Os scores de cobrança <b>priorizam as carteiras com maior chance de recuperação</b> e reduzem perdas operacionais.</p></div>
          %s
        </li>
      </ol>''' % (fila(), OKC % (' o', 'm3.5 8.5 3 3 6-7'), OKC % (' x', 'm4.5 4.5 7 7m0-7-7 7'), canais(), OKC % ('', 'm3.5 8.5 3 3 6-7'), graf)
sub(r'<ol class="s3-steps">.*?</ol>', passos)

# ================================================================ 4. desafios
rep('<h2>Cinco desafios de rede que <b>os dados resolvem</b></h2>', '<h2>Cinco desafios da operação que <b>os dados resolvem</b></h2>')
rep('Veja qual deles é <b>o da sua rede hoje</b>.', 'Veja qual deles é <b>o da sua operação hoje</b>.')
DES = [
    ('Discar para número desatualizado', '<b>Números atualizados no discador</b>, com bloqueio de chamadas para óbitos e terceiros.'),
    ('Insistir no canal em que o cliente não responde', '<b>Canal ideal de contato</b> para cada cliente.'),
    ('Cobrar com dado defasado', '<b>Dados atualizados todos os dias</b>, sem a defasagem de 22% a 35% ao ano dos birôs tradicionais.'),
    ('API que trava no pico da operação', '<b>APIs rápidas, com 99,9% de estabilidade</b>, que não travam a sua esteira nos picos de operação.'),
    ('Fraude cadastral', '<b>Validações cruzadas contínuas</b> de CPF, CNPJ, vínculos e restritivos.'),
]
rows = '\n'.join('        <li><p class="dp-a"><span class="vh">Hoje: </span><s>%s</s></p><p class="dp-b"><span class="vh">Com os dados da IU360: </span>%s</p></li>' % d for d in DES)
sub(r'(?<=<p class="dp-h" aria-hidden="true"><span>Hoje</span><span>Com os dados da IU360</span></p>\n      )<ol>.*?</ol>', '<ol>\n%s\n      </ol>' % rows)

# ================================================================ 5. a diferença
sub(r'<p class="vs-k" role="rowheader">Apoio ao seu time</p>\s*<p class="vs-a" role="cell">.*?</p>\s*<p class="vs-b" role="cell">.*?</p>',
    '<p class="vs-k" role="rowheader">Para liberar um teste</p>\n        <p class="vs-a" role="cell">Burocracia contratual e semanas para liberar testes</p>\n'
    '        <p class="vs-b" role="cell"><b>Menos etapas e menos papelada</b>, com mais proximidade</p>')

# ================================================================ 6. resultados
rep('<h2>Redes que usaram os dados <b>bateram a meta</b> e pagaram menos por cliente</h2>',
    '<h2>Operações de cobrança e de risco <b>já usam os dados</b> da IU360</h2>')
sub(r'<ul class="s5-n">.*?</ul>', '''<ul class="s5-n">
      <li><b>Score</b><strong>de cobrança para um BPO de bancos</strong><span><b>Cobrança para bancos.</b> Melhores resultados de cobrança nos bancos atendidos e aumento nas vendas com a base segmentada.</span></li>
      <li><b>90%</b><strong>dos e-commerces brasileiros com o score de risco e fraude</strong><span><b>Risco e fraude.</b> Dados de cadastro na origem, múltiplos contatos e perfil de consumo, fornecidos desde 2016.</span></li>
    </ul>''')

# ================================================================ 7. o dado em 4 dimensões
rep('<h2>O dado chega à sua rede <b>validado, limpo, analisado e atualizado</b></h2>', '<h2>O dado chega à sua operação <b>validado, limpo, analisado e atualizado</b></h2>')
rep('sem registro duplicado, classificado no Perfil A e atualizado hoje.', 'sem registro duplicado, com score de cobrança e atualizado hoje.')
rep('<span class="rc-k o">Perfil A</span><span class="rc-k">Compra todo mês</span>', '<span class="rc-k o">Score de cobrança</span><span class="rc-k">Risco e fraude</span>')
rep('<p><b>Clusters sob medida</b>, que revelam comportamentos e potenciais de consumo.</p>', '<p><b>Clusters sob medida e scores</b> para venda, cobrança, risco e fraude.</p>')

# ================================================================ 8. soluções
rep('<h2><b>Soluções modulares</b>, do estudo da base à integração com o seu CRM</h2>', '<h2><b>Soluções modulares</b>, da atualização cadastral à criação de score</h2>')
sub(r'<p class="lead">Na conversa de diagnóstico.*?</p>', '<p class="lead">Use um módulo ou <b>combine vários</b>, conforme o momento da sua operação.</p>')


def ico(d):
    return '<svg viewBox="0 0 48 48" aria-hidden="true">%s</svg>' % d


IC = {
    'atu': '<path d="M39 24a15 15 0 1 1-4.400-10.600"/><path class="o" d="M39 8v9h-9"/>'.replace('4.400', '4.4').replace('10.600', '10.6'),
    'list': '<rect x="8" y="7" width="32" height="34" rx="5"/><path d="M23 17h11M23 24h11M23 31h11"/><path class="o" d="m13.5 17 2 2 3.5-4M13.5 24l2 2 3.5-4M13.5 31l2 2 3.5-4"/>',
    'bars': '<path d="M8 40h32"/><rect x="11" y="24" width="6" height="12" rx="1.5"/><rect x="21" y="16" width="6" height="20" rx="1.5"/><rect class="o" x="31" y="8" width="6" height="28" rx="1.5"/>',
    'esc': '<path d="M24 6 9 12v11c0 9 6 16 15 19 9-3 15-10 15-19V12Z"/><path class="o" d="m17 24 5 5 9-10"/>',
    'api': '<path d="m17 15-9 9 9 9M31 15l9 9-9 9"/><path class="o" d="m27 10-6 28"/>',
}
sub(r'<ul class="bn">.*?</ul>', '''<ul class="bn">
      <li>%s<h3>Atualização Cadastral</h3><p>Mantenha a sua base atualizada, evite contatos inválidos e reduza custos operacionais, <b>elevando o índice de contato efetivo</b> da operação.</p><div class="bn-s"><p><b>+255 mi</b><span>de perfis de pessoas físicas</span></p></div></li>
      <li>%s<h3>Data First</h3><p>Validação de dado cadastral com alta precisão e segurança, para <b>garantir a qualidade das informações</b> desde a entrada na base.</p></li>
      <li>%s<h3>Criação de Score, Risco e Fraude</h3><p>Scores de cobrança desenvolvidos a partir de centenas de dados para <b>priorizar as carteiras com maior chance de recuperação</b> e reduzir perdas operacionais.</p></li>
      <li>%s<h3>Prevenção de Fraudes</h3><p>Análise preditiva de risco com <b>validação cruzada de CPF, CNPJ, vínculos e restritivos</b> em tempo real, conforme a LGPD.</p></li>
      <li class="dk"><div class="bn-t">%s<h3>APIs Customizáveis</h3><p>Enriquecimento e atualização de dados <b>integrados ao seu CRM, esteira ou discador</b>, para automatizar processos.</p></div><div class="bn-s"><p><b>&lt;180 ms</b><span>de tempo de resposta nas consultas</span></p><p><b>99,9%%</b><span>de estabilidade</span></p></div></li>
    </ul>''' % (ico(IC['atu']), ico(IC['list']), ico(IC['bars']), ico(IC['esc']), ico(IC['api'])))

# ================================================================ 10. como funciona
rep('<h2>Do formulário à conversa de diagnóstico <b>em três passos</b></h2>', '<h2>Do formulário ao resultado do teste <b>em três passos</b></h2>')
rep('<p>Para <b>agendar a conversa</b>.</p>', '<p>Para <b>combinar o teste</b>.</p>')
sub(r'(<li style="--i:2"><span class="nm" aria-hidden="true">3</span><div class="s7-v" aria-hidden="true">).*?</li>',
    '<li style="--i:2"><span class="nm" aria-hidden="true">3</span><div class="s7-v" aria-hidden="true">%s</div>'
    '<h3>A IU360 roda o teste em 1%% da sua base</h3><p>E <b>apresenta o resultado</b> para você.</p></li>' % passo3())

# ================================================================ 11. dúvidas
sub(r'(?<=<div class="faq" id="faq">\n).*?(?=\n      </div>)', '''        <details name="faq" open><summary>Como funciona o teste gratuito?</summary><p>Você separa <b>1% da sua base</b> e a IU360 roda atualização cadastral e scores de cobrança, sem custo. No fim, você vê quantos contatos voltam a ser alcançáveis.</p></details>
        <details name="faq"><summary>O que significa dados direto da fonte?</summary><p>Birôs secundários vendem cadastros reciclados, que perdem de 22% a 35% de precisão por ano. A IU360 <b>capta e valida os dados direto na fonte oficial e nas operadoras</b> e atualiza a base todos os dias.</p></details>
        <details name="faq"><summary>Dá para integrar ao meu discador ou à minha esteira?</summary><p><b>Sim.</b> O enriquecimento e a validação podem ser integrados por APIs e conectores, direto ao seu CRM, esteira ou discador.</p></details>
        <details name="faq"><summary>Quais empresas podem contratar?</summary><p><b>Bancos, financeiras e empresas de cobrança e risco</b> que processam grandes volumes.</p></details>''')

# ================================================================ 12. fechamento
rep('Diagnóstico gratuito</span><i style="--p:1"', 'Teste gratuito</span><i style="--p:1"')

# ================================================================ comentários do código
for a_, b_ in (('funciona para rede como a minha?', 'funciona para operação como a minha?'), ('quero ver isso da minha rede', 'quero ver isso da minha operação')):
    rep(a_, b_)

# ================================================================ CSS próprio da página de cobrança
CSS = r'''/* ===== Página de cobrança: fila do discador, canal ideal e grade das soluções com cinco módulos ===== */
.lk .fq{max-width:330px}
.qc{position:absolute;transform:translateY(-50%);padding:6px 10px;border-radius:980px;background:var(--w);font-size:14px;font-weight:600;line-height:1.15;letter-spacing:0;white-space:nowrap;transition:opacity .3s linear;transition-delay:calc(var(--i)*220ms + .7s)}
.qc.o{background:var(--ink);color:#fff}
.js .il4:not(.in) .nw{opacity:0;transform:translateY(-14px)}
.js .il4:not(.in) .qc{opacity:0}
.il2 .lk-c{transition:opacity .3s linear 1s}
.js .il2:not(.in) .lk-c{opacity:0}
.il4 .il-f{flex-wrap:wrap;gap:8px 20px}
.il4 .il-f span:not(.okc){display:inline-flex;align-items:center;gap:8px}
.okc.o{background:var(--or)}
.okc.x{background:#8A8A8A}

/* ===== Cara própria da página de cobrança (tudo com o prefixo [data-pg=cob], para ganhar das regras da página de franquias) ===== */

/* 1. Topo: ilha grafite, cartão do formulário branco e o mostrador de 360° no lugar do globo */
[data-pg=cob] .hero{margin:8px;padding-top:56px;border-radius:28px;background:var(--ink);color:#fff;--pad:12px}
[data-pg=cob] .top{top:8px;--lg-iu:#fff}
[data-pg=cob] .hero h1,[data-pg=cob] .hero .chip,[data-pg=cob] .proof b,[data-pg=cob] .sub b{color:#fff}
[data-pg=cob] .sub,[data-pg=cob] .proof span{color:#D6D6D6}
[data-pg=cob] .dl{position:absolute;z-index:0;pointer-events:none;--d:150px;width:var(--d);height:var(--d);left:100%;top:10px;margin:calc(var(--d)/-2) 0 0 calc(var(--d)/-2);animation:dl 240s linear infinite}
@keyframes dl{to{transform:rotate(360deg)}}
[data-pg=cob] .cardw::after{background:#606060}
[data-pg=cob] .card{background:var(--w);color:var(--ink)}
[data-pg=cob] .card .steps{color:var(--ink2)}
[data-pg=cob] .card .steps i{background:var(--line)}
[data-pg=cob] .card .steps i.on{background:var(--or)}
[data-pg=cob] .card .f label,[data-pg=cob] .card .f legend{color:var(--ink)}
[data-pg=cob] .card .f input,[data-pg=cob] .card .f select{border-color:var(--edge)}
[data-pg=cob] .card .f input:hover,[data-pg=cob] .card .f select:hover{border-color:var(--ink2)}
[data-pg=cob] .card .f input:focus,[data-pg=cob] .card .f select:focus{border-color:var(--ink);box-shadow:0 0 0 4px rgba(242,147,0,.3)}
[data-pg=cob] .card .f .bad{border-color:var(--bad);box-shadow:none}
[data-pg=cob] .card .radios span{background:var(--w);color:var(--ink);border-color:var(--edge)}
[data-pg=cob] .card .radios input:checked+span{background:var(--ink);border-color:var(--ink);color:#fff}
[data-pg=cob] .card .radios input:focus-visible+span{box-shadow:0 0 0 4px rgba(242,147,0,.4)}
[data-pg=cob] .card .fine,[data-pg=cob] .card .btn-t,[data-pg=cob] .card .sent p{color:var(--ink2)}
[data-pg=cob] .card .fine.bad{color:var(--bad)}
[data-pg=cob] .card .btn-t:hover{color:var(--ink)}
[data-pg=cob] .card :focus-visible{outline-color:var(--ink)}
[data-pg=cob] .card .sent .ok{background:var(--ink)}
[data-pg=cob] .card .sent .ok svg{stroke:#fff}

/* 2. O problema: faixa clara, com a cena em um palco grafite à esquerda */
[data-pg=cob] .s2 .sc{background:var(--ink)}
.sc .ua,.sc-i .ua{transition:opacity .35s linear;transition-delay:calc(var(--i)*130ms + .3s)}
.js .sc:not(.in) .ua{opacity:0}
.sb-c{position:absolute;transform:translate(0,-100%);padding:7px 12px;border-radius:980px;background:#fff;color:var(--ink);font-size:14px;font-weight:600;line-height:1.15;letter-spacing:0;white-space:nowrap}
.sb-c.d{background:#606060;color:#fff}
.sb-c.q{transform:translate(-76%,0);background:var(--or)}
[data-pg=cob] .s2 .bud{background:var(--mist)}
[data-pg=cob] .bud-b{background:#DCDCDC}
[data-pg=cob] .lg2{color:var(--ink2)}
[data-pg=cob] .lg2 i{background:#C2C2C2}
[data-pg=cob] .lg2 i.o{background:var(--or)}

@media(min-width:700px){
  [data-pg=cob] .top{top:12px}
  [data-pg=cob] .hero{margin:12px;padding-top:104px;border-radius:36px;--pad:28px}
}
@media(min-width:1000px){
  [data-pg=cob] .hero{margin:16px;border-radius:44px;--pad:32px;min-height:min(calc(100vh - 32px),900px);padding:104px 0 64px}
  [data-pg=cob] .top{top:24px}
  [data-pg=cob] .dl{--d:min(840px,58vw);left:calc(50% + min(26vw,365px) + 120px);top:50%}

  [data-pg=cob] .s2-g{grid-template-columns:minmax(0,7fr) minmax(0,5fr);grid-template-areas:"mk mk" "sc h" "sc bud"}

  /* 3. Os três passos lado a lado, cada um no seu cartão (na de franquias o desenho fica preso ao lado do texto) */
  [data-pg=cob] .s3-g{display:block;margin-top:72px}
  [data-pg=cob] .s3-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:auto 1fr;gap:0 20px;margin:0}
  [data-pg=cob] .st{display:grid;grid-row:span 2;grid-template-rows:subgrid;gap:0;border-radius:var(--tile);background:var(--w);overflow:hidden}
  [data-pg=cob] .st .st-t{display:block;grid-column:auto;padding:36px 32px 4px;border-left:0}
  [data-pg=cob] .st .nb{background:var(--ink);border-color:var(--ink);color:#fff}
  [data-pg=cob] .st h3{color:var(--ink);font-size:24px}
  [data-pg=cob] .st .st-t p{max-width:none}
  [data-pg=cob] .st .st-t p b{color:var(--ink)}
  [data-pg=cob] .st .il{grid-column:auto;grid-row:auto;position:static;opacity:1;visibility:visible;align-self:stretch;align-content:start;gap:16px;padding:24px 20px 20px;border-radius:0}
  [data-pg=cob] .st .il-h{min-height:45px;align-content:start}
  [data-pg=cob] .st .il-t{font-size:16px}
  [data-pg=cob] .st .ch{max-width:230px}
  [data-pg=cob] .st .lk{padding:12px 8px 10px}
  [data-pg=cob] .st .lk-i{max-width:none}
  [data-pg=cob] .st .lk .fq{max-width:236px}
  [data-pg=cob] .st .il1 .pf{padding:16px 0 0;gap:10px}
  [data-pg=cob] .st .pf>p{font-size:16px}
  [data-pg=cob] .st .il-f{padding-top:14px;font-size:14px}

  /* 4. Desafios: um quadro só, com cinco linhas numeradas. Cada linha lê "hoje" e, depois da seta, "com os dados da IU360" */
  [data-pg=cob] .sd .wrap{grid-template-columns:minmax(0,1fr)}
  [data-pg=cob] .sd-h{display:contents}
  [data-pg=cob] .sd-h h2{max-width:17em}
  [data-pg=cob] .sd-h .lead{margin-top:20px}
  [data-pg=cob] .sd .btn{order:3;margin-top:48px}
  [data-pg=cob] .dp{order:2;margin-top:56px;padding:12px 44px 16px;border-radius:var(--tile);background:var(--mist);counter-reset:d;--cols:40px minmax(0,5fr) 28px minmax(0,6fr)}
  [data-pg=cob] .dp-h,[data-pg=cob] .dp li{display:grid;grid-template-columns:var(--cols);gap:0 28px;align-items:center}
  [data-pg=cob] .dp-h{padding:24px 0 18px;font-size:15px}
  [data-pg=cob] .dp-h span{grid-column:2;text-decoration:none}
  [data-pg=cob] .dp-h span+span{grid-column:4;color:var(--ink)}
  [data-pg=cob] .dp-h span::before,[data-pg=cob] .dp-h span+span::before{content:none}
  [data-pg=cob] .dp ol{display:block;border:0}
  [data-pg=cob] .dp li{padding:30px 0;border:0;border-top:1px solid #DCDCDC;counter-increment:d}
  [data-pg=cob] .dp li::before{content:counter(d);grid-column:1;grid-row:1;display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--ink);color:#fff;font-size:16px;font-weight:700;line-height:1;letter-spacing:0}
  [data-pg=cob] .dp li::after{content:"";grid-column:3;grid-row:1;width:28px;height:28px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 28 28' fill='none' stroke='%23F29300' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 14h19M16 7l7 7-7 7'/%3E%3C/svg%3E") center/contain no-repeat}
  [data-pg=cob] .dp-a{grid-column:2;grid-row:1;font-size:21px;line-height:1.3;color:var(--ink2)}
  [data-pg=cob] .dp-a s{text-decoration:none}
  [data-pg=cob] .dp-b{grid-column:4;grid-row:1;font-size:19px;line-height:1.42}

  /* 8. Soluções: o título fica parado à esquerda e os cinco módulos descem à direita, cada um com nome e texto juntos */
  [data-pg=cob] .s11 .wrap{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);column-gap:72px;align-items:start}
  [data-pg=cob] .s11 .mk{grid-column:1/-1}
  [data-pg=cob] .s11 .hd2{display:block;grid-column:1;grid-row:2/4;position:sticky;top:112px}
  [data-pg=cob] .s11 .hd2 .lead{margin:20px 0 0}
  [data-pg=cob] .s11 .bn{grid-column:2;grid-row:2;grid-template-columns:minmax(0,1fr);gap:12px;margin-top:0}
  [data-pg=cob] .s11 .btn{grid-column:2;grid-row:3;justify-self:start;margin-top:32px}
  [data-pg=cob] .s11 .bn li:nth-child(n){grid-column:auto;display:grid;grid-template-columns:56px minmax(0,1fr);gap:0 24px;align-items:start;align-content:start;padding:28px 32px}
  [data-pg=cob] .s11 .bn-t{display:contents}
  [data-pg=cob] .s11 .bn svg{grid-column:1;grid-row:1/3;width:56px;height:56px;padding:11px;border-radius:16px;margin:0}
  [data-pg=cob] .s11 .bn h3{grid-column:2;font-size:22px;line-height:1.2}
  [data-pg=cob] .s11 .bn li>p,[data-pg=cob] .s11 .bn-t>p{grid-column:2;margin-top:8px;font-size:17px;line-height:1.45;max-width:none}
  [data-pg=cob] .s11 .bn .bn-s{grid-column:2;display:flex;flex-wrap:wrap;gap:10px 40px;margin:18px 0 0;padding:16px 0 0;border:0;border-top:1px solid var(--line)}
  [data-pg=cob] .s11 .bn .dk .bn-s{border-top-color:rgba(255,255,255,.2)}
  [data-pg=cob] .s11 .bn-s p{display:flex;align-items:baseline;gap:10px}
  [data-pg=cob] .s11 .bn-s b{font-size:28px}
  [data-pg=cob] .s11 .bn-s span{margin:0}
}
'''
anchor = '@media(prefers-reduced-motion:reduce){'
rep(anchor, CSS + anchor)

# ---------------------------------------------------------------- marcações da cara própria
rep('<html lang="pt-BR" data-hero="b">', '<html lang="pt-BR" data-hero="b" data-pg="cob">')
# o mostrador de 360° (linguagem do manual da marca) entra no lugar do globo: três anéis de traços, a cada 2, 10 e 30 graus
rep('<canvas class="glb" id="glb" aria-hidden="true"></canvas>',
    '<svg class="dl" viewBox="-500 -500 1000 1000" aria-hidden="true" focusable="false" fill="none">'
    '<circle r="474" stroke="#fff" stroke-opacity=".3" stroke-width="12" stroke-dasharray="1.6 14.945"/>'
    '<circle r="468" stroke="#fff" stroke-opacity=".5" stroke-width="24" stroke-dasharray="2 79.681"/>'
    '<circle r="462" stroke="#F29300" stroke-width="36" stroke-dasharray="3 238.903"/>'
    '<circle r="410" stroke="#fff" stroke-opacity=".2" stroke-width="1.5" vector-effect="non-scaling-stroke"/>'
    '<circle r="330" stroke="#fff" stroke-opacity=".24" stroke-width="1.5" stroke-dasharray="2 9" vector-effect="non-scaling-stroke"/>'
    '<circle cx="410" r="7" fill="#F29300"/></svg>')
rep('<section class="sec bk s2" id="problema">', '<section class="sec bw s2" id="problema">')
# os três desenhos ficam sempre visíveis: cada um entra quando aparece na tela, como no celular
rep("const wide = matchMedia('(min-width:1000px)');", "const wide = matchMedia('(min-width:99999px)');")

out = os.path.join(BASE, 'cobranca', 'index.html')
io.open(out, 'w', encoding='utf-8', newline='\n').write(h)
print('cobranca/index.html: %d bytes' % len(h.encode('utf-8')))
resto = {w: len(re.findall(w, h, re.I)) for w in ('diagn', 'agendar', 'conversa', r'\brede', 'franqu', 'varejo', 'Perfil', 'loja', 'unidade')}
print('palavras da página de franquias que sobraram:', resto)
