# -*- coding: utf-8 -*-
"""Ajuste de conversão da LP IU360 (dez/2026).

Parte SEMPRE do index.html original (git show main:index.html) e grava o index.html novo,
então pode rodar de novo sem acumular mudanças:

    git show main:index.html > ../_ferramentas/_base.html
    python ../_ferramentas/ajuste-conversao.py ../_ferramentas/_base.html index.html

O que faz: tira a porta de escolha, leva o formulário para a primeira tela, deixa o topo só
com logo e botão, reordena as seções e abre o conteúdo que exigia clique ou arraste.
Os ids do formulário (#lead, #mLead, #formMsg, #mNext...) ficam iguais, para a integração
da IU360 (envio, captcha e tags) encaixar sem mudança.
"""
import io, re, sys

SRC, DST = sys.argv[1], sys.argv[2]
s = io.open(SRC, encoding='utf-8').read().replace('\r\n', '\n')


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'esperava {count}, achei {n}: {old[:80]!r}'
    s = s.replace(old, new)


def rex(pat, new, count=1):
    global s
    s, n = re.subn(pat, (lambda m: new(m)) if callable(new) else (lambda m: new), s, flags=re.S)
    assert n == count, f'esperava {count}, achei {n}: {pat[:80]!r}'


def cut_lines(start, end, new=None, inclusive=True):
    """Troca da 1ª linha que começa com `start` até a 1ª linha seguinte que começa com `end` (ignora indentação)."""
    global s
    L = s.split('\n')
    a = next(i for i, l in enumerate(L) if l.lstrip().startswith(start))
    b = next(i for i in range(a + 1, len(L)) if L[i].lstrip().startswith(end))
    if not inclusive:
        b -= 1
    L[a:b + 1] = [] if new is None else [new]
    s = '\n'.join(L)


def grab(pat):
    m = re.search(pat, s, re.S)
    assert m, pat[:80]
    return m.group(0)


V, F = 'varejo', 'financeiro'
only = lambda tag, cls, txt_v, txt_f, extra='': (f'<{tag} class="{cls}"{extra} data-only="{V}">{txt_v}</{tag}>\n    '
                                                 f'<{tag} class="{cls}"{extra} data-only="{F}">{txt_f}</{tag}>')
span = lambda v, f: f'<span data-only="{V}">{v}</span><span data-only="{F}">{f}</span>'

# Ofertas em teste aprovadas pelo comercial (ata de dez/2026). Subtítulos: os que já estão no ar.
H1 = (f'Faça o <em>diagnóstico gratuito</em> da sua base de dados', f'Faça um <em>teste gratuito</em> em 1% da sua base')
SUB = ('Há mais de 12 anos, a IU360 mostra quem são os seus clientes mais rentáveis e onde estão os próximos.',
       'Rodamos atualização cadastral direto da fonte e scores de cobrança em 1% da sua base, sem custo, para você medir o ganho de contato antes de contratar.')
MSUB = (SUB[0], 'Rodamos atualização cadastral e scores de cobrança em 1% da sua base, sem custo, para você medir o ganho de contato antes de contratar.')
EB = ('Para varejo, franquias e agências', 'Para cobrança, bancos e financeiras')
CTA = span('Quero meu diagnóstico gratuito', 'Quero meu teste gratuito')

# ---------- 1. Página de um público só: nada de lente salva no navegador ----------
rep("var s=localStorage.getItem('iu360-lens');if(s==='varejo'||s==='financeiro')d.setAttribute('data-lens',s);", '')

# ---------- 2. Celular ----------
cut_lines('<div class="m-gate" id="mGate"', '<header class="m-top">', inclusive=False)          # porta de entrada
rex(r'\n\s*<div class="seg m-seg" role="group".*?</div>', '')                                      # chave Varejo/Financeiro
MFORM = grab(r'<form id="mLead" novalidate>.*?</form>')
STATS = grab(r'<div class="stats a" style="--d:4">.*?\n  </div>')
cut_lines('<section class="m-sec m-hero" id="m-inicio">', '</section>', f'''  <section class="m-sec m-hero" id="m-inicio">
    {only('p', 'm-eb', EB[0], EB[1])}
    {only('h1', '', H1[0], H1[1]).replace(' class=""', '')}
    {only('p', 'm-lead', MSUB[0], MSUB[1])}
    <div class="m-form-in m-hform" id="mFormHome">
        {MFORM}
    </div>
    {STATS.replace('class="stats a" style="--d:4"', 'class="stats m-r" style="--i:1"')}
  </section>''')
rex(r'<div class="m-form-in m-r" style="--i:2" id="mFormHome">\s*<form id="mLead" novalidate>.*?</form>\s*</div>',
    '<button type="button" class="btn btn-p m-r" style="--i:2" data-m-open="mForm">Agendar diagnóstico <svg class="ic" aria-hidden="true"><use href="#i-arrow"/></svg></button>')
rex(r'<button type="button" class="m-burger".*?</button>', '')                                     # barra só com o botão
cut_lines('<div class="m-sheet" id="mMenu"', '<div class="m-sheet" id="mForm"', inclusive=False)   # menu de 10 links

m = re.search(r'(  <section class="m-sec.*?</section>\n)(?=\n  <div class="m-bar">)', s, re.S)
blocks = re.findall(r'  <section class="m-sec.*?</section>\n', m.group(1), re.S)
byid = {re.search(r'id="([^"]+)"', b).group(1): b for b in blocks}
order = ['m-inicio', 'm-desafios', 'm-diferenca', 'm-dimensoes', 'm-solucoes', 'm-resultados', 'm-porque', 'm-grupo', 'm-governanca', 'm-faq', 'm-contato', 'm-fim']
assert sorted(order) == sorted(byid), sorted(byid)
s = s.replace(m.group(1), '\n'.join(byid[k] for k in order))

rex(r"\n  \(\(\) => \{\n    const hero = \$\('\.m-hero'\), stats = .*?\n  \}\)\(\);\n", '\n')   # números do topo ficam fixos
cut_lines("const mGate = $('#mGate');", "requestAnimationFrame(() => $('.m-hero').classList.add('in'));", inclusive=False)

# ---------- 3. Desktop: sem porta, topo só com logo e botão ----------
cut_lines('<div class="gate play" id="gate"', '<canvas id="universe"', inclusive=False)
rex(r'  <nav class="chapters" id="chapters".*?</nav>\n  <div class="seg" role="group".*?</div>\n',
    '  <nav class="chapters" id="chapters" hidden style="display:none" aria-hidden="true"><i class="chapters-bar"></i></nav>\n')

# ---------- 4. Desktop: primeira tela com oferta, apoio e formulário ----------
FORM = grab(r'<form id="lead" class="glass" novalidate>.*?</form>')
L = s.split('\n')
a = next(i for i, l in enumerate(L) if l.startswith('<section class="scene on" id="inicio"'))
b = next(i for i in range(a, len(L)) if L[i].startswith('</section>'))
ndl, hz = L[a + 1], L[a + 2]
assert 'hero-ndl' in ndl and 'horizon' in hz
L[a:b + 1] = [f'''<section class="scene on" id="inicio" data-name="Início">
{ndl}
{hz}
 <div class="sc-scroll"><div class="sc-in" id="s-hero">
  <div class="hx">
   <div class="hx-l veil">
    {only('p', 'mono hero-eb a', EB[0], EB[1], ' style="--d:0"')}
    {only('h1', 'a', H1[0], H1[1], ' style="--d:1"')}
    {only('p', 'lead a', SUB[0], SUB[1], ' style="--d:2"')}
   </div>
   <div class="hx-r">
      {FORM}
   </div>
  </div>
  {STATS}
 </div></div>
</section>''']
s = '\n'.join(L)

# ---------- 5. Desktop: fechamento leva de volta ao formulário (um formulário só na página) ----------
cut_lines('<section class="scene" id="contato"', '</section>', '''<section class="scene" id="contato" data-name="Contato">
 <div class="sc-scroll"><div class="sc-in center">
  <div class="cls">
    <h2 class="a" style="--d:1" data-only="varejo">Vamos juntos <em>além dos dados</em></h2>
    <h2 class="a" style="--d:1" data-only="financeiro">Teste os dados <em>na sua própria base</em></h2>
    <p class="lead a" style="--d:2" data-only="varejo">Entenda na prática como os dados direto da fonte podem transformar a margem e a eficiência da sua empresa.</p>
    <p class="lead a" style="--d:2" data-only="financeiro">Separe 1% da sua base e veja, sem custo, quantos contatos voltam a ser alcançáveis com dados direto da fonte.</p>
    <ol class="steps a" style="--d:3">
      <li><b>1</b><span>Você preenche o formulário no topo da página.</span></li>
      <li><b>2</b><span>Um especialista chama você no WhatsApp informado.</span></li>
      <li><b>3</b><span>Agendamos uma conversa de diagnóstico da sua operação.</span></li>
    </ol>
    <div class="cta-row a" style="--d:4"><a href="#inicio" data-go="0" data-cta class="btn btn-p">Agendar diagnóstico <svg class="ic"><use href="#i-arrow"/></svg></a></div>
  </div>
 </div></div>
</section>''')
n = s.count('href="#contato" data-go="9" class="btn btn-p"')
assert n >= 5, n
s = s.replace('href="#contato" data-go="9" class="btn btn-p"', 'href="#inicio" data-go="0" data-cta class="btn btn-p"')

# ---------- 6. Desktop: ordem das seções ----------
m = re.search(r'<main>\n\n(.*?)(?=<footer class="ft")', s, re.S)
blocks = re.findall(r'<section class="scene.*?</section>\n', m.group(1), re.S)
byid = {re.search(r'id="([^"]+)"', b).group(1): b for b in blocks}
order = ['inicio', 'desafios', 'diferenca', 'dimensoes', 'solucoes', 'resultados', 'diferenciais', 'ecossistema', 'confianca', 'faq', 'contato']
assert sorted(order) == sorted(byid), sorted(byid)
s = s.replace(m.group(1), '\n'.join(byid[k] for k in order) + '\n')

# ---------- 7. JS do desktop: cenas por id (não por posição), sem porta ----------
rex(r"  const FORMS = \[\n.*?\n  \];", """  const HID = { a: 'sphere', scale: .3, cx: .5, cy: .5, alpha: 0 };
  const FORM_BY = {
    inicio: { a: root.dataset.lens === 'financeiro' ? 'ring360f' : 'ring360v', scale: .74, cx: .5, cy: .55, alpha: 1, pitch: 1.18, speed: .05, m: { scale: .92, cx: .5, cy: .5 } },
    dimensoes: { a: 'sphere', scale: .26, cx: .78, cy: .46, alpha: 1, pitch: .34, speed: .16, m: { scale: .18, cx: .5, cy: .2 } },
    ecossistema: { a: 'disc', scale: .5, cx: .5, cy: .55, alpha: 0, pitch: .42, speed: .1 } };
  const FORMS = scenes.map(sc => FORM_BY[sc.id] || HID);
  const I_DIM = scenes.findIndex(sc => sc.id === 'dimensoes'), I_RES = scenes.findIndex(sc => sc.id === 'resultados');""")
cut_lines("const gate = $('#gate'); let gateOpen = false;", "try { const s = localStorage.getItem('iu360-lens')",
          "  const gateOpen = false;\n  { const sel = $('#segmento'); if (sel) sel.value = root.dataset.lens; }")
cut_lines("if (location.hash && location.hash !== '#inicio'", "if (savedLens)")
rep("$$('[data-go]').forEach(a => a.addEventListener('click', e => { e.preventDefault(); go(+a.dataset.go); }));",
    """$$('[data-go]').forEach(a => a.addEventListener('click', e => { e.preventDefault();
    const id = (a.getAttribute('href') || '').slice(1), n = scenes.findIndex(sc => sc.id === id);
    if ('cta' in a.dataset) { const far = cur !== 0; go(0); setTimeout(() => $('#nome')?.focus({ preventScroll: true }), far ? 1350 : 0); return; }
    go(n < 0 ? 0 : n); }));""")
rep("if (cur === 1) setForm({ ...FORMS[1], a: shapes[i]", "if (cur === I_DIM) setForm({ ...FORMS[I_DIM], a: shapes[i]")
rep("api[1] = { enter: () => show(i)", "api[I_DIM] = { enter: () => show(i)")
rep("api[5] = { enter: () => { if (reduce) return;", "api[I_RES] = { enter: () => { if (reduce) return;")

# ---------- 8. Botões e textos que acompanham a oferta de cada página ----------
n = s.count('>Agendar diagnóstico')
assert n >= 10, n
s = s.replace('>Agendar diagnóstico', '>' + CTA)
rep('<h2 id="mFormT">Agendar <em>diagnóstico</em></h2>', f'<h2 id="mFormT">{span("Diagnóstico <em>gratuito</em>", "Teste <em>gratuito</em>")}</h2>')
STEP3 = span('Agendamos uma conversa de diagnóstico da sua operação.', 'Rodamos o teste em 1% da sua base e apresentamos o resultado.')
rep('<span>Agendamos uma conversa de diagnóstico da sua operação.</span>', f'<span>{STEP3}</span>', 2)
rep('para agendar a reunião.</p>', f'{span("para agendar a reunião.", "para combinar o seu teste gratuito.")}</p>', 2)
rep('<p class="m-lead">Um especialista chama você no WhatsApp para agendar a conversa.</p>',
    f'<p class="m-lead">Um especialista chama você no WhatsApp para {span("agendar a conversa.", "combinar o teste.")}</p>')

# ---------- 9. Estilo da primeira tela ----------
CSS = """<style id="conversao">
/* Primeira tela: oferta à esquerda, formulário à direita, números embaixo */
#s-hero{max-width:1320px}
#inicio .hero-ndl{display:none}
#inicio .split .wi{transition:transform .7s var(--ease-x);transition-delay:calc(var(--wi,0)*22ms)}
.reveal #inicio .a{transition-duration:.55s!important;transition-delay:calc(var(--d,0)*45ms)!important}
.hx{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:clamp(24px,4.5vw,76px);align-items:center;width:100%}
.hx-l{display:grid;gap:clamp(12px,2.2vh,22px);justify-items:start;text-align:left}
#s-hero h1{font-size:clamp(32px,min(4vw,6.6vh),64px);max-width:15ch;text-wrap:balance}
#s-hero .lead{max-width:48ch;margin:0}
#s-hero .stats{margin-top:clamp(10px,2.4vh,26px)}
.top>.btn{display:inline-flex!important;margin-left:auto;transition:opacity .4s,transform .6s var(--ease-x),box-shadow .6s var(--ease-x)}
body.at-start .top>.btn{opacity:0;pointer-events:none}
.cls{display:grid;gap:clamp(16px,2.6vh,28px);justify-items:center;text-align:center;max-width:760px;margin-inline:auto}
.cls .steps{text-align:left}
@media(max-width:980px){.hx{grid-template-columns:minmax(0,1fr);justify-items:center}.hx-l{justify-items:center;text-align:center}#s-hero .lead{margin-inline:auto}.hx-r{width:100%;max-width:560px}}
/* Celular: formulário logo abaixo do título e do apoio */
.m-hero{min-height:0;padding-bottom:40px}
.m-hform{width:100%;max-width:480px;margin-top:8px;text-align:left}
#cel .m-hero .stats{width:100%;margin-top:14px}
.m-row{grid-template-columns:minmax(0,1fr);gap:6px}
.m-row .btn-p{order:-1}
#cel form .m-back{width:100%;min-height:44px;background:none;box-shadow:none;font-size:14.5px}
</style>
"""
rep('</head>', CSS + '</head>')

# ---------- 10. Seções abertas: nada de carrossel, aba ou "toque para ver" ----------
IC = lambda name: f'<svg class="ic" aria-hidden="true"><use href="#i-{name}"/></svg>'

# 10a. Desafios (desktop): os 5 cartões lado a lado
rex(r'\n\s*<div class="ch-ctrl a".*?</button></div></div>', '', 2)
rex(r"  \(\(\) => \{\n    const all = \$\$\('\.chx'\)\.map\(.*?addEventListener\('resize', refresh\);\n  \}\)\(\);\n", '')

# 10b. Quatro motivos (desktop): os 4 abertos em grade
rep('<section class="scene dark auto" id="diferenciais"', '<section class="scene dark" id="diferenciais"')
rex(r'<div class="mv-nav a".*?</button></div></div>\n', '\n')
rep('<article class="mv-p">', '<article class="mv-p on">', 3)
rex(r'\s*<button type="button" class="mv-tab".*?</button>', '', 4)
rex(r"    const sec = mv\.closest\('\.scene'\), ps = .*?\n(?=    const count = )", "    const sec = mv.closest('.scene'), ps = $$('.mv-p', mv); let seen = false, counted = false;\n    if (!reduce) $$('dt[data-to]', mv).forEach(dt => dt.textContent = '+0M');\n\n")
rep("if (cur !== 1 || !seen || bHold || reduce) return;", "if (!seen || bHold || reduce) return;")
rex(r"    function show\(k, user\) \{\n      k = \(k \+ ps\.length\).*?\$\('#mvNext'\)\.addEventListener\('click', \(\) => show\(cur \+ 1, true\)\);\n", '')
rep("if (seen && !counted && cur === 0) { counted = true;", "if (seen && !counted) { counted = true;")
rex(r"    if \(matchMedia\('\(hover:hover\) and \(pointer:fine\)'\)\.matches && !reduce\) \{\n      let ev = null, raf = 0;\n      mv\.addEventListener\('pointerenter'.*?    api\[idx\] = \{ next: .*?\};\n",
    "    if (matchMedia('(hover:hover) and (pointer:fine)').matches && !reduce) ps.forEach(p => p.addEventListener('pointermove', e => { const r = p.getBoundingClientRect();\n      p.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100).toFixed(1) + '%'); p.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100).toFixed(1) + '%'); }));\n")

# 10c. Ecossistema (desktop): as 6 empresas escritas ao lado do mostrador
panel = grab(r'<div class="ec-panel a" style="--d:4">.*?</button></div>\n    </div>')
chips = re.findall(r'data-t="([^"]*)" data-p="([^"]*)" data-c="([^"]*)"', panel)
assert len(chips) == 6, len(chips)
li = ''.join(f'\n      <li class="ec-it" data-t="{t}"><span class="ec-ct">{c}</span><h3>{t}' + ('<em class="ec-here">você está aqui</em>' if k == 0 else '') + f'</h3><p>{d}</p></li>' for k, (t, d, c) in enumerate(chips))
s = s.replace(panel, f'<ul class="ec-list a" style="--d:4">{li}\n    </ul>')
rep("chips = $$('.ec-chip', ec), segs = $$('.ec-seg i', ec), card = $('.ec-card', ec), cnt = $('.ec-count b', ec);", "chips = $$('.ec-it', ec);")
rex(r"      chips\.forEach\(\(c, i\) => \{ c\.setAttribute\('aria-selected'.*?\}, reduce \? 0 : 260\);\n", "      chips.forEach((c, i) => c.classList.toggle('on', i === k));\n")
rep("chips.forEach((c, k) => c.addEventListener('click', () => pick(k, true)));", "chips.forEach((c, k) => c.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') pick(k); }));")
rep("card.classList.add('home'); lay(); pick(0);", "lay(); pick(0);")
rep("const chips = [...document.querySelectorAll('#ec .ec-chip')];", "const chips = [...document.querySelectorAll('#ec .ec-it')];")
rex(r"\n  chips\.forEach\(ch => \{ const name = ch\.dataset\.t, f = LOGOS\.grupoCor\[name\].*?\}\);\n", '\n')

# 10d. Dúvidas (desktop): fica a versão original, com clique (lista de perguntas + painel da resposta)

# 10e. Dimensões (desktop): as 4 juntas; a esfera de partículas segue como ilustração
d4 = grab(r'  <div class="d4">.*?</div>\n  <div class="tabs a".*?</div>\n')
dims = re.findall(r'<article class="dim(?: on)?"><h2>(.*?)</h2><p class="lead">(.*?)</p><div class="fact"><strong>(.*?)</strong><span>(.*?)</span></div></article>', d4)
names = re.findall(r'<span class="mono">(\d\d)</span><strong>(.*?)</strong>', d4)
assert len(dims) == 4 and len(names) == 4
s = s.replace(d4, """  <div class="dx">
    <h2 class="a" style="--d:1">O dado em <em>4 dimensões</em></h2>
    <ol class="dx-g a" style="--d:2">""" + ''.join(f'\n      <li class="dx-i"><span class="dx-n"><i>{int(n)}</i>{nm}</span><h3>{h}</h3><p>{l}</p><div class="dx-f"><strong>{f}</strong><span>{fs}</span></div></li>' for (n, nm), (h, l, f, fs) in zip(names, dims)) + """
    </ol>
  </div>
""")
rex(r"    const sec = \$\('#dimensoes'\), tabs = \$\$\('\.tab', sec\).*?    api\[I_DIM\] = \{ enter: \(\) => show\(i\), resize: \(\) => show\(i\) \};\n    show\(0\);\n",
    """    const sec = $('#dimensoes'), its = $$('.dx-i', sec), shapes = ['sphere', 'lattice', 'clusters', 'rings'];
    let i = 0, hold = false;
    function show(n) {
      i = (n + its.length) % its.length;
      its.forEach((d, q) => d.classList.toggle('on', q === i));
      if (cur === I_DIM) setForm({ ...FORMS[I_DIM], a: shapes[i], speed: i === 3 ? .45 : .16 }); later(60, 900);
    }
    its.forEach((d, k) => { d.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { hold = true; show(k); } }); d.addEventListener('pointerleave', () => { hold = false; }); });
    if (!reduce) setInterval(() => { if (!hold && cur === I_DIM && !document.hidden) show(i + 1); }, 4200);
    api[I_DIM] = { enter: () => show(i), resize: () => show(i) };
    show(0);
""")

# 10f. Soluções (desktop): tira só a instrução de toque
rep(' Toque em um módulo para vê-lo em destaque.</p>', '</p>')

# 10g. Celular · Desafios: lista em vez de arrastar
rex(r'\n\s*<div class="m-pager" aria-hidden="true">.*?</div>', '', 2)

# 10h. Celular · Diferença: dois blocos na ordem de leitura (o modelo tradicional, depois o direto da fonte)
dif = grab(r'<section class="m-sec m-dark m-dif" id="m-diferenca" data-side="n">.*?</section>')
hd = re.search(r'<div class="m-hd m-r">.*?</div>', dif, re.S).group(0)
hd = hd.replace('<p class="m-lead">Toque nos dois lados e compare.</p>', '<p class="m-lead">No modelo tradicional, a base perde de 22% a 35% de precisão cadastral por ano, e cada contato defasado é um custo que a sua operação paga sem retorno.</p>')
assert 'No modelo tradicional' in hd
# o título segue a mesma ordem dos blocos (e do desktop): tradicional primeiro
hd = hd.replace('<h2><em>Direto da fonte</em> × modelo tradicional</h2>', '<h2>Modelo tradicional × <em>dados direto da fonte</em></h2>')
assert '<h2>Modelo tradicional × <em>dados direto da fonte</em></h2>' in hd
aria = re.search(r'<div class="m-dots" data-dots role="img" aria-label="(.*?)">', dif).group(1)
rows = re.findall(r'<span class="v" data-t="(.*?)" data-n="(.*?)">', dif)
assert len(rows) == 4, len(rows)
s = s.replace(dif, f"""<section class="m-sec m-dark m-dif" id="m-diferenca" data-side="t">
    {hd}
    <p class="m-cx-cap m-r" style="--i:1">Os mesmos 100 cadastros, 12&nbsp;meses depois. Cada ponto é <b>1&nbsp;cadastro</b>.</p>
    <div class="m-cx t m-r" style="--i:2" id="mField">
      <p class="m-cx-tag">Modelo tradicional</p>
      <p class="m-cx-n"><b class="m-valid">100</b><span>de 100 seguem válidos</span></p>
      <div class="m-dots" data-dots role="img" aria-label="{aria}"></div>
      <div class="m-tl" aria-hidden="true"><i></i></div>
      <p class="m-tl-k" aria-hidden="true"><span>hoje</span><span>mês <b class="m-month">0</b> de 12</span></p>
      <p class="m-dots-k" aria-hidden="true"><span class="k-ok"><i></i>válido</span><span class="k-l"><i></i>desatualizado</span><span class="k-q"><i></i>pode estar desatualizado</span></p>
      <ul class="m-cx-l">""" + ''.join(f'\n        <li>{IC("x")}<span>{t}</span></li>' for t, n in rows) + f"""
      </ul>
    </div>
    <div class="m-cx n m-r" style="--i:3">
      <p class="m-cx-tag">Direto da fonte</p>
      <p class="m-cx-n"><b>100</b><span>de 100 seguem válidos</span></p>
      <div class="m-dots" aria-hidden="true">{'<i></i>' * 100}</div>
      <p class="m-dots-k" aria-hidden="true"><span class="k-ok"><i></i>válido</span><span>atualização diária na fonte oficial e nas operadoras</span></p>
      <ul class="m-cx-l">""" + ''.join(f'\n        <li>{IC("check")}<span>{n}</span></li>' for t, n in rows) + """
      </ul>
    </div>
  </section>""")
rep("let side = 'n', timer = 0, seen = false;", "let side = 't', timer = 0, seen = false;")
rep("    go.addEventListener('click', () => set(side === 't' ? 'n' : 't'));\n", '')
rep("      swap.forEach(e => { e.textContent = e.dataset[s]; }); $('span', go).textContent = go.dataset[s];\n", '')

# 10i. Celular · Soluções: os 5 módulos em lista
def mods(m):
    b = m.group(0)
    ics = re.findall(r'<button type="button" role="tab"[^>]*><svg class="ic" aria-hidden="true"><use href="#i-([a-z]+)"/></svg></button>', b)
    arts = re.findall(r'<article class="m-mod(?: on)?"><span class="m-mod-n">.*?</span><h3>(.*?)</h3><p>(.*?)</p>(<span class="m-kpi"><b>.*?</b>.*?</span>)?<span class="m-mod-for">', b)
    assert len(ics) == 5 and len(arts) == 5, (len(ics), len(arts))
    return f'<ol class="m-mods m-r" style="--i:1" data-only="{m.group(1)}">' + ''.join(
        f'\n      <li class="m-card-w"><span class="m-ic">{IC(i)}</span><h3>{h}</h3><p>{p}</p>{k}</li>' for i, (h, p, k) in zip(ics, arts)) + '\n    </ol>'
rex(r'<div class="m-rackx m-r" style="--i:1" data-only="(\w+)">.*?<div class="m-rack-nav">.*?</div>\n    </div>', mods, 2)
rep(' Toque em um módulo da pilha para ver o que ele faz.</p>', '</p>')

# 10j. Celular · Cases: "como chegamos lá" sempre aberto
rep('<details class="m-how"><summary>Como chegamos lá</summary>', '<div class="m-how"><p class="m-how-k">Como chegamos lá</p>', 4)
rep('</ol></details></article>', '</ol></div></article>', 4)

# 10k. Celular · Grupo 360: fica o clique na órbita; o cartão ganha contador e "próxima empresa"
rep('<p class="m-ec-desc">Soluções avançadas em dados, enriquecimento e modelagem, no braço de inteligência do Grupo&nbsp;360.</p>\n    </div>',
    '<p class="m-ec-desc">Soluções avançadas em dados, enriquecimento e modelagem, no braço de inteligência do Grupo&nbsp;360.</p>\n'
    '      <p class="m-ec-nav"><span class="m-ec-ct">1 de 6</span><button type="button" class="m-ec-next">Próxima empresa ' + IC('right') + '</button></p>\n    </div>')
rep("      if (!reduce) { card.classList.remove('sw'); void card.offsetWidth; card.classList.add('sw'); }\n    }));\n  })();\n",
    "      if (!reduce) { card.classList.remove('sw'); void card.offsetWidth; card.classList.add('sw'); }\n"
    "      $('.m-ec-ct', card).textContent = (chips.indexOf(b) + 1) + ' de ' + chips.length;\n    }));\n"
    "    $('.m-ec-next', card).addEventListener('click', () => chips[(chips.findIndex(c => c.getAttribute('aria-selected') === 'true') + 1) % chips.length].click());\n"
    "  })();\n")

# 10l. Celular · Dúvidas: fica a sanfona original (toque para abrir); a primeira já vem aberta
rep('<details name="m-faq"><summary>O que significa', '<details name="m-faq" open><summary>O que significa')

# 10m. Celular · Dimensões: trilha numerada (1 a 4) no lugar do "01 · Fonte"
rex(r'<li><span class="n">0(\d) · (.*?)</span><h3>', lambda m: f'<li><span class="n"><i>{m.group(1)}</i>{m.group(2)}</span><h3>', 4)

CSS2 = """<style id="secoes-abertas">
/* Desktop · Desafios: os 5 lado a lado */
.ch-track{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.2vw,20px);overflow:visible;scroll-snap-type:none;cursor:auto;user-select:auto;-webkit-user-select:auto;padding:0!important;margin:0!important;-webkit-mask-image:none!important;mask-image:none!important}
.ch,.ch:not(.cur){flex:none;min-height:0;opacity:1;transform:none;filter:none;cursor:auto;gap:16px;padding:10px 10px 22px;border-radius:24px;grid-template-rows:auto 1fr}
.ch:not(.cur):hover{opacity:1;filter:none}
.ch:hover,.ch:not(.cur):hover{transform:translateY(-4px);box-shadow:inset 0 0 0 1px rgba(255,255,255,.6),0 0 0 1.5px rgba(242,147,0,.55),0 30px 60px -36px rgba(63,63,63,.42)}
.ch-art{min-height:0;aspect-ratio:3/2;padding:12px 8px 8px;border-radius:16px}
.ch-body{padding:0 10px;align-content:start;gap:8px}
.ch h3{font-size:clamp(17px,1.35vw,20px)}
.ch p{font-size:14px;line-height:1.5}
@media(max-width:1180px){.ch-track{grid-template-columns:repeat(6,minmax(0,1fr))}.ch,.ch:not(.cur){grid-column:span 2}.ch:nth-child(4){grid-column:2/span 2}}
/* Desktop · Quatro motivos: grade 2 x 2 */
.mv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;height:auto;container-type:normal}
.mv-p,.mv-p.on{flex:none;display:block;box-shadow:inset 0 0 0 1px rgba(244,244,244,.12)!important}
.mv-b{position:relative;inset:auto;opacity:1;visibility:visible;height:100%}
.mv-in{width:auto;height:100%;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:none;gap:clamp(14px,1.6vw,26px);padding:clamp(18px,1.8vw,28px)}
.mv-copy{align-content:start;gap:14px}
.mv-big{display:block;font-size:clamp(38px,3.4vw,54px)}
.mv-copy h3{display:block;font-size:clamp(20px,1.7vw,26px);margin-bottom:8px}
.mv-copy p{font-size:14.5px}
.mv-facts{margin-top:14px;padding-top:12px;gap:8px 24px}
.mv-facts dt{font-size:clamp(20px,1.7vw,26px)}
.mv-vis{min-height:210px;height:auto}
@media(max-width:1100px){.mv{height:auto}.mv-in{grid-template-columns:1fr}}
/* Desktop · Ecossistema: lista das empresas */
.ec-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(16px,2.8vh,30px) clamp(20px,2.6vw,40px)}
.ec-it{position:relative;display:grid;gap:5px;align-content:start;padding-left:18px}
.ec-it::before{content:"";position:absolute;left:0;top:2px;bottom:2px;width:2px;border-radius:2px;background:var(--line-2);transition:background .5s}
.ec-it.on::before{background:var(--orange)}
.ec-ct{font-size:11.5px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--orange)}
.ec-it h3{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-size:clamp(18px,1.5vw,22px);font-weight:600;letter-spacing:-.02em;line-height:1.2;color:var(--ink)}
.ec-it p{font-size:14px;line-height:1.5;color:var(--ink-2);max-width:34ch}
@media(max-width:860px){.ec-list{grid-template-columns:1fr}}
/* Desktop · Dúvidas: perguntas e respostas à vista */
/* Desktop · Dimensões: trilha numerada de 1 a 4 (como no celular), esfera à direita */
.dx{display:grid;gap:clamp(22px,3.6vh,40px);align-content:center;flex:1;min-height:0;width:min(58%,700px)}
.dx-g{--g:clamp(20px,3.2vh,34px);list-style:none;margin:0;padding:0 0 0 58px;display:grid;gap:var(--g)}
.dx-i{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(190px,.6fr);grid-template-rows:auto auto 1fr;gap:4px 28px;align-items:start}
.dx-i:not(:last-child)::after{content:"";position:absolute;left:-40.5px;top:44px;bottom:calc(-1*var(--g) + 8px);width:1px;background:rgba(242,147,0,.4)}
.dx-n{grid-column:1/-1;font-size:12px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;line-height:36px;color:var(--ink-2)}
.dx-n i{position:absolute;left:-58px;top:0;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:15px;font-weight:700;letter-spacing:0;line-height:1;color:var(--orange);box-shadow:inset 0 0 0 1.5px rgba(242,147,0,.7);transition:background .5s,color .5s}
.dx-i.on .dx-n i{background:var(--orange);color:#fff}
.dx-i h3{grid-column:1;font-size:clamp(20px,1.75vw,26px);font-weight:600;letter-spacing:-.03em;line-height:1.15;color:var(--ink)}
.dx-i h3 em{font-style:normal;color:inherit}
.dx-i p{grid-column:1;font-size:15.5px;line-height:1.5;color:var(--ink-2)}
.dx-f{grid-column:2;grid-row:2/span 2;display:grid;gap:4px;padding:14px 16px;border-radius:16px;background:rgba(255,255,255,.07)}
.dx-f strong{font-size:clamp(18px,1.5vw,22px);font-weight:600;letter-spacing:-.03em;line-height:1.1;color:var(--orange)}
.dx-f span{font-size:13.5px;line-height:1.4;color:var(--ink-2)}
@media(max-width:1180px){.dx-i{grid-template-columns:minmax(0,1fr)}.dx-f{grid-column:1;grid-row:auto;margin-top:6px}}
@media(max-width:860px){.dx{width:100%;padding-top:30vh}}
/* Celular · Desafios em lista */
.m-car{display:grid;gap:10px;overflow:visible;margin:0;padding:0;scroll-snap-type:none}
.m-ch{flex:none;grid-template-rows:none;grid-template-columns:34% minmax(0,1fr)}
.m-ch .m-art{aspect-ratio:auto;height:100%;min-height:112px;border-bottom:0;border-right:1px solid var(--line)}
.m-ch-b{padding:14px 16px 16px;gap:6px}
#cel .m-ch-b h3{font-size:15.5px;line-height:1.25}
.m-ch-b p{font-size:14px;line-height:1.45}
@media(min-width:620px){html.cel .m-ch{flex-basis:auto}}
/* Celular · Diferença com os dois lados */
.m-field-s{min-height:0}
.m-field-s.n{display:grid;grid-template-columns:18px minmax(0,1fr);gap:8px;padding-top:10px;border-top:1px solid var(--line);color:var(--ink)}
.m-field-s.n .ic{width:15px;height:15px;margin-top:3px;stroke-width:2.2;color:var(--orange)}
/* Celular · Soluções em lista */
.m-mods{list-style:none;padding:0;display:grid;gap:10px}
.m-mods li{display:grid;grid-template-columns:40px minmax(0,1fr);gap:5px 14px;padding:16px;align-content:start}
.m-mods .m-ic{grid-row:1/4;width:40px;height:40px;border-radius:14px}
#cel .m-mods h3{font-size:15.5px;line-height:1.25;letter-spacing:-.02em}
.m-mods p{font-size:14px;line-height:1.45;color:var(--ink-2)}
.m-mods .m-kpi{grid-column:2;justify-self:start;margin:4px 0 0}
/* Celular · Cases */
.m-how-k{padding:13px 2px 2px;font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-2)}
/* Celular · Grupo 360 */
/* Celular · Dúvidas */
</style>
"""
rep('</head>', CSS2 + '</head>')

# ---------- 11. Celular: texto maior, respiro e linha fina no lugar de caixa ----------
CSS3 = """<style id="celular-claro">
#cel .m-sec{padding-top:72px;gap:26px}
#cel .m-hero{padding-top:calc(86px + env(safe-area-inset-top));gap:14px}
#cel .m-dark{margin-top:72px;padding:46px 18px 38px}
#cel .m-faq-box{margin-top:72px;padding:44px 20px 14px}
#cel .m-hd{gap:14px}
#cel .m-dark .m-hd,#cel .m-faq-box .m-hd{padding-inline:0}
#cel .m-hd .m-kick{display:flex;align-items:center;gap:10px;margin-bottom:10px;padding-bottom:14px;border-bottom:1px solid var(--line-2);font-size:11.5px;letter-spacing:.14em;color:var(--ink-2)}
#cel .m-hd .m-kick::before{content:attr(data-n);width:auto;height:auto;border-radius:0;background:none;box-shadow:none;color:var(--orange)}
#cel h2{font-size:clamp(29px,8.2vw,36px);line-height:1.12}
#cel .m-lead{font-size:17px;line-height:1.55}
#cel .m-hero .m-lead{font-size:16.5px;max-width:36ch}
#cel .m-form-in .m-lead{font-size:15.5px;line-height:1.5}
/* Desafios: número, título, texto e a ilustração como apoio */
#cel .m-car{gap:0}
#cel .m-ch{grid-template-columns:minmax(0,1fr);gap:18px;padding:28px 0 32px;border-top:1px solid var(--line-2);background:none;box-shadow:none;border-radius:0;overflow:visible}
#cel .m-ch:first-child{border-top:0;padding-top:0}
#cel .m-ch:last-child{padding-bottom:0}
#cel .m-ch .m-ch-b{order:1;padding:0;gap:10px}
#cel .m-ch .m-art{order:2;aspect-ratio:240/150;height:auto;min-height:0;border:1px solid var(--line);border-radius:22px;overflow:hidden}
#cel .m-ch-b span{font-size:46px;font-weight:300;letter-spacing:-.05em;line-height:1;color:var(--orange)}
#cel .m-ch-b h3{font-size:22px;line-height:1.18;letter-spacing:-.025em;font-weight:600}
#cel .m-ch-b p{font-size:16.5px;line-height:1.55}
/* Diferença */
/* Dimensões */
/* Soluções e Quatro motivos: linhas com ícone, sem caixa */
#cel .m-mods,#cel .m-four{grid-template-columns:minmax(0,1fr);gap:0}
#cel .m-mods li,#cel .m-four li,#cel .m-four li:nth-child(1){grid-template-columns:44px minmax(0,1fr);gap:6px 16px;min-height:0;padding:22px 0;background:none;color:inherit;box-shadow:none;border-radius:0;border-top:1px solid var(--line-2)}
#cel .m-mods li:first-child,#cel .m-four li:first-child{border-top:0;padding-top:0}
#cel .m-mods .m-ic,#cel .m-four .m-ic{grid-row:1/4;width:44px;height:44px;border-radius:14px;margin:0}
#cel .m-four .n{display:none}
#cel .m-mods h3,#cel .m-four h3{font-size:18.5px;line-height:1.25;font-weight:600;align-self:center}
#cel .m-mods p,#cel .m-four p,#cel .m-four li:nth-child(1) p{grid-column:2;font-size:16px;line-height:1.5;color:var(--ink-2)}
#cel .m-mods .m-kpi{font-size:13.5px;margin-top:6px}
#cel .m-note{font-size:16px;line-height:1.5;text-align:left;padding:0}
/* Cases */
#cel .m-case{gap:16px;padding:24px 20px}
#cel .m-cap{font-size:16px}
#cel .m-res{font-size:16px;line-height:1.4;padding:15px 16px}
#cel .m-how-k{font-size:12px;letter-spacing:.12em;padding-top:16px}
#cel .m-how ol{gap:12px}
#cel .m-how li{font-size:16px;line-height:1.35}
#cel .m-auth{font-size:16.5px;line-height:1.55;text-align:left;padding:8px 0 0}
/* Grupo 360 */
/* Governança, Dúvidas e fechamento */
#cel .m-seal{padding:24px 20px 20px;gap:18px}
#cel .m-seal-l li{grid-template-columns:minmax(0,1fr);gap:4px;padding:14px 0}
#cel .m-seal-l b{font-size:19px}
#cel .m-seal-l span{font-size:16px;line-height:1.45}
#cel .m-end .steps li{font-size:16px;line-height:1.45}
</style>
"""
rep('</head>', CSS3 + '</head>')

# ---------- 12. Leitura no desktop e peso na abertura do celular ----------
CSS4 = """<style id="ajustes-finos">
#cel .m-hero .stats span{font-size:14px;line-height:1.35;color:var(--ink-2)}
#cel form label{font-size:14px}
#cel .m-sec:not(.m-hero):not(.m-faq-box){content-visibility:auto;contain-intrinsic-size:auto 1300px}
.ch p{font-size:15px}
.mv-copy p{font-size:15.5px}
.ec-it p{font-size:15.5px}
</style>
"""
rep('</head>', CSS4 + '</head>')
# no celular, os logos só carregam quando a faixa de clientes ou o Grupo 360 se aproximam da tela
rep("  putLogos(C);\n", "  const logosOn = () => { putLogos(C);\n")
rep("    if (im.complete && im.naturalWidth) paint(); else im.addEventListener('load', paint, { once: true });\n  });\n",
    "    if (im.complete && im.naturalWidth) paint(); else im.addEventListener('load', paint, { once: true });\n  });\n  };\n"
    "  if ('IntersectionObserver' in window) { const lo = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { lo.disconnect(); logosOn(); } }, { rootMargin: '900px 0px' }); $$('.m-marq, .m-orbit').forEach(el => lo.observe(el)); } else logosOn();\n")
# o script de logos do desktop não roda no celular (antes baixava ~25 imagens que o celular nem mostra)
rep("(() => {\n  const img = (src, alt) => { const i = new Image();", "(() => {\n  if (document.documentElement.classList.contains('cel')) return;\n  const img = (src, alt) => { const i = new Image();")

# ---------- 12b. Celular: cada seção com um formato próprio ----------
CSS5 = """<style id="formatos-proprios">
/* A diferença: primeiro o modelo tradicional (apagado), depois o direto da fonte (em destaque) */
#cel .m-dif{gap:26px}
.m-cx-cap{font-size:16px;line-height:1.45;color:var(--ink-2)}
.m-cx-cap b{font-weight:600;color:var(--ink)}
.m-cx{display:grid;gap:14px}
.m-cx.n{margin-top:6px;padding:24px 18px 10px;border-radius:24px;background:rgba(242,147,0,.1);box-shadow:inset 0 0 0 1px rgba(242,147,0,.6)}
.m-cx-tag{font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-3)}
.m-cx.n .m-cx-tag{color:var(--orange)}
.m-cx-n{display:flex;align-items:baseline;flex-wrap:wrap;gap:4px 12px;margin-top:-4px}
.m-cx-n b{font-size:46px;font-weight:500;letter-spacing:-.045em;line-height:1;color:var(--ink)}
.m-cx.n .m-cx-n b{color:var(--orange)}
.m-cx-n span{font-size:16px;color:var(--ink-2)}
.m-cx.n .m-dots i{background:var(--orange)}
.m-cx .m-tl-k{margin-top:-6px}
.m-cx .m-tl-k b{color:var(--ink)}
#cel .m-cx .m-dots-k{justify-content:flex-start;gap:6px 16px;font-size:13px}
#cel .m-cx .m-dots-k>span:first-child{display:inline-flex;flex-basis:auto;color:var(--ink-3)}
.m-cx.n .m-dots-k .k-ok i{background:var(--orange)}
.m-cx-l{list-style:none;margin:4px 0 0;padding:0;display:grid}
.m-cx-l li{display:grid;grid-template-columns:20px minmax(0,1fr);gap:12px;padding:14px 0;border-top:1px solid var(--line);font-size:16.5px;line-height:1.45;color:var(--ink-2)}
.m-cx-l .ic{width:18px;height:18px;margin-top:3px;stroke-width:2.2;color:var(--ink-3)}
.m-cx.n .m-cx-l li{color:var(--ink);font-weight:500;border-top-color:rgba(242,147,0,.28)}
.m-cx.n .m-cx-l .ic{color:var(--orange)}
/* 4 dimensões: trilha de 1 a 4; a prova de cada passo fica numa caixa à parte */
#cel .m-dims{position:relative;gap:36px;padding-left:48px}
#cel .m-dims::before{content:"";position:absolute;left:15.5px;top:16px;bottom:40px;width:1px;background:linear-gradient(var(--orange),rgba(242,147,0,.2))}
#cel .m-dims li{position:relative;gap:8px;padding:0;border:0;border-radius:0;background:none;box-shadow:none}
#cel .m-dims .n{display:block;font-size:12px;line-height:32px;letter-spacing:.16em;color:var(--ink-2)}
#cel .m-dims .n i{position:absolute;left:-48px;top:0;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font-style:normal;font-size:15px;font-weight:700;letter-spacing:0;line-height:1;color:#fff;background:var(--orange)}
#cel .m-dims h3{font-size:23px;font-weight:600;line-height:1.15;letter-spacing:-.025em}
#cel .m-dims p{font-size:16.5px;line-height:1.55}
#cel .m-dims .m-dim-f{display:grid;gap:4px;margin-top:8px;padding:14px 16px;border:0;border-radius:16px;background:rgba(255,255,255,.07)}
#cel .m-dims .m-dim-f b{font-size:24px;font-weight:600;letter-spacing:-.03em;line-height:1.1;color:var(--orange)}
#cel .m-dims .m-dim-f span{font-size:14.5px;line-height:1.4;color:var(--ink-2)}
/* Grupo 360: toque na órbita ou em "próxima empresa" */
#cel .m-ec-card{gap:10px;padding:24px 20px 12px;min-height:0}
#cel .m-ec-name{font-size:26px!important;font-weight:600}
#cel .m-ec-desc{font-size:16.5px;line-height:1.5;min-height:4.5em}
.m-ec-nav{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:4px;padding-top:6px;border-top:1px solid var(--line)}
.m-ec-ct{font-size:13px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-3)}
.m-ec-next{display:inline-flex;align-items:center;gap:8px;min-height:48px;font-size:16px;font-weight:600;color:var(--orange)}
.m-ec-next .ic{width:16px;height:16px;stroke-width:2.2}
/* Dúvidas: sanfona com texto maior */
#cel .m-faq summary{min-height:64px;padding:16px 16px 16px 18px;font-size:17.5px;font-weight:600;line-height:1.3;letter-spacing:-.015em}
#cel .m-faq details p{padding:0 18px 20px;font-size:16px;line-height:1.55}
</style>
"""
rep('</head>', CSS5 + '</head>')

# fechamento do celular: mesma troca
rep('<h2>Vamos juntos <em>além dos dados</em></h2>\n      <p class="m-lead">Uma conversa de diagnóstico mostra onde os dados direto da fonte podem gerar resultado na sua operação.</p>',
    '<h2 data-only="varejo">Vamos juntos <em>além dos dados</em></h2>\n      <h2 data-only="financeiro">Teste os dados <em>na sua própria base</em></h2>\n'
    '      <p class="m-lead" data-only="varejo">Uma conversa de diagnóstico mostra onde os dados direto da fonte podem gerar resultado na sua operação.</p>\n'
    '      <p class="m-lead" data-only="financeiro">Separe 1% da sua base e veja, sem custo, quantos contatos voltam a ser alcançáveis com dados direto da fonte.</p>')

# ---------- 13. Número de capítulo fixo no HTML e barra fixa fora do caminho ----------
# (contador de CSS não atravessa seções com content-visibility, então o número vai escrito)
_n = [0]
def _num(m):
    _n[0] += 1
    return '%s<p class="m-kick" data-n="%02d">' % (m.group(1), _n[0])
s, _k = re.subn(r'(<div class="m-hd[^"]*">\s*)<p class="m-kick">', _num, s)
assert _k == 9, _k
# a barra fixa some também quando o botão do fechamento está na tela (antes ficavam dois botões iguais colados)
rep("    new IntersectionObserver(([e]) => root.classList.toggle('m-bar-off', e.isIntersecting), { rootMargin: '0px 0px -12px 0px' }).observe($('#mFormHome'));",
    "    { const vis = new Set(); const bo = new IntersectionObserver(es => { es.forEach(e => vis[e.isIntersecting ? 'add' : 'delete'](e.target)); root.classList.toggle('m-bar-off', vis.size > 0); }, { rootMargin: '0px 0px -12px 0px' }); [$('#mFormHome'), $('#m-contato [data-m-open]')].forEach(el => el && bo.observe(el)); }")

# ---------- 14. Desempenho no desktop ----------
# 14a. As partículas (WebGL) só iniciam no primeiro gesto do visitante ou 3 s depois do carregamento.
#      Sem placa de vídeo real (ambiente de teste), iniciar o WebGL travava a tela por ~650 ms.
rep("  const GLR = (() => {\n", "  const mkGL = () => {\n")
rep("  })();\n  const ctx = GLR ? null : cv.getContext('2d');\n", "  };\n  let GLR = null, ctx = null, glOn = false;\n")
rep("  const SPR_D = GLR ? [] : PAL_D.map(c => sprite(c, true)), SPR_L = GLR ? [] : PAL_L.map(c => sprite(c, false));\n",
    "  let SPR_D = [], SPR_L = [];\n"
    "  function startGL() { if (glOn) return; GLR = mkGL(); if (!GLR) { ctx = cv.getContext('2d'); SPR_D = PAL_D.map(c => sprite(c, true)); SPR_L = PAL_L.map(c => sprite(c, false)); }\n"
    "    glOn = true; dirty = true; inT = performance.now(); document.documentElement.classList.add('gl'); if (reduce) draw(performance.now()); }\n")
rep("    if (!reduce && window.__lenis) window.__lenis.raf(t);\n    const dt = Math.min(50, t - last || 16); last = t;\n",
    "    if (!reduce && window.__lenis) window.__lenis.raf(t);\n    if (!glOn) { last = t; if (!reduce) requestAnimationFrame(draw); return; }\n    const dt = Math.min(50, t - last || 16); last = t;\n")
rep("document.fonts?.ready.then(() => later(0)); requestAnimationFrame(draw);\n",
    "document.fonts?.ready.then(() => later(0)); requestAnimationFrame(draw);\n"
    "  { const evs = ['pointermove', 'pointerdown', 'keydown', 'wheel', 'touchstart', 'scroll']; let armed = false;\n"
    "    const fire = () => { if (armed) return; armed = true; evs.forEach(e => removeEventListener(e, fire)); setTimeout(startGL, 80); };\n"
    "    if (reduce) startGL(); else { evs.forEach(e => addEventListener(e, fire, { passive: true }));\n"
    "      const idle = () => setTimeout(fire, 3000); if (document.readyState === 'complete') idle(); else addEventListener('load', idle); } }\n")

# 14b. Três efeitos fixos de tela cheia pesavam na primeira pintura (medido um a um):
#      o desfoque atrás do logo, a vinheta (body::before) e o granulado (body::after).
#      - desfoque do logo: só liga depois de rolar; no topo não há nada atrás dele para desfocar.
#      - celular: três sombras desfocadas (cartão do formulário, botão laranja, painel inferior) custavam
#        de 0,3 a 0,5 s na primeira pintura; entram junto com a classe "fx".
#      - desktop: as sombras desfocadas da primeira tela (formulário, botões laranja, cartões de Desafios)
#        seguem a mesma regra; o contorno fino de cada peça fica desde o início.
#      - desktop: o véu claro atrás do texto do topo (degradê radial) só existe para as partículas não
#        atrapalharem a leitura; ele entra junto com elas (classe "gl"). Custava ~0,35 s na primeira pintura.
#      - vinheta e granulado: entram com a classe "fx", 0,7 s depois do primeiro gesto ou 3,7 s depois do carregamento.
rep("</head>", """<style id="desempenho">
html:not(.cel) body:not(.rolou) .top>.logo::before{display:none}
html:not(.fx) body::before,html:not(.fx) body::after{display:none}
html.fx body::before,html.fx body::after{transition:opacity .9s ease}
@starting-style{html.fx body::before,html.fx body::after{opacity:0}}
html.cel:not(.fx) #cel .m-hform,html.cel:not(.fx) #cel .btn-p,html.cel:not(.fx) .m-sheet-p{box-shadow:none}
html.cel #cel .m-hform{transition:box-shadow .9s ease}
@media(prefers-color-scheme:dark){html.cel:not(.fx) #cel .m-hform{box-shadow:inset 0 0 0 1px var(--line-2)}}
html:not(.gl) .hx-l.veil::before{display:none}
html:not(.cel):not(.fx) .btn-p{box-shadow:inset 0 1px 0 rgba(255,255,255,.2)}
html:not(.cel):not(.fx) form.glass{box-shadow:none}
html:not(.cel) form.glass{transition:box-shadow .9s ease}
html:not(.cel):not(.fx) .ch:not(.cur){box-shadow:inset 0 0 0 1px rgba(255,255,255,.6),0 0 0 1px rgba(63,63,63,.08)}
</style>
</head>""")
rep("  const check = () => { busy = false; if (!logo) return;\n", "  const check = () => { busy = false; cl.toggle('rolou', scrollY > 8); if (!logo) return;\n")
rep("</body>", """<script>
(() => { const evs = ['pointermove', 'pointerdown', 'keydown', 'wheel', 'touchstart', 'scroll']; let ok = false;
  const on = () => { if (ok) return; ok = true; evs.forEach(e => removeEventListener(e, on)); setTimeout(() => document.documentElement.classList.add('fx'), 700); };
  evs.forEach(e => addEventListener(e, on, { passive: true }));
  const idle = () => setTimeout(on, 3000); if (document.readyState === 'complete') idle(); else addEventListener('load', idle); })();
</script>
</body>""")

# 14c. Celular: o script lia posições na abertura (scrollY e largura do carrossel) e forçava o
#      navegador a montar a página dentro do próprio script. As leituras passam a acontecer só quando usadas.
rep("  let ly = scrollY, acc = 0, q = 0;\n", "  let ly = -1, acc = 0, q = 0;\n")
rep("    const y = scrollY, d = y - ly; ly = y; acc = (d > 0) === (acc > 0) ? acc + d : d;\n",
    "    const y = scrollY; if (ly < 0) ly = y; const d = y - ly; ly = y; acc = (d > 0) === (acc > 0) ? acc + d : d;\n")
rep("    cars.push({ measure });\n", "    cars.push({ measure: () => { step = 0; } });\n")

# ---------- 15. Acessibilidade: papéis que a tag não aceita ----------
# <article role="listitem"> e <article role="tabpanel"> são combinações inválidas (auditoria aria-allowed-role).
s, n = re.subn(r'(<article class="(?:m-ch|ch)\b[^"]*") role="listitem"', r'\1', s); assert n >= 10, n
s, n = re.subn(r'(<div class="(?:m-car|ch-track)\b[^"]*"(?: style="[^"]*")?) role="list"', r'\1 role="group"', s); assert n >= 2, n
s, n = re.subn(r'<article (class="fq-panel a".*?</footer>\s*)</article>', r'<div \1</div>', s, flags=re.S); assert n == 1, n

io.open(DST, 'w', encoding='utf-8', newline='\n').write(s)
print('ok', len(s))
