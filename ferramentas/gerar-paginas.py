# -*- coding: utf-8 -*-
"""Gera as duas páginas independentes a partir da fonte única.

    fonte:  index.html              (tem o conteúdo dos dois públicos, marcado com data-only)
    saída:  franquias/index.html    (varejo, franquias e agências)
            cobranca/index.html     (cobrança, bancos e financeiras)

Cada página sai só com o conteúdo do seu público. Depois de editar o index.html, rode:

    python ferramentas/gerar-paginas.py
"""
import io, os, re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, 'index.html')

PAGINAS = {
    'franquias': {
        'lens': 'varejo',
        'title': 'IU360 · Diagnóstico gratuito da sua base de dados',
        'desc': 'Há mais de 12 anos, a IU360 mostra quem são os seus clientes mais rentáveis e onde estão os próximos.',
    },
    'cobranca': {
        'lens': 'financeiro',
        'title': 'IU360 · Teste gratuito em 1% da sua base',
        'desc': 'Rodamos atualização cadastral direto da fonte e scores de cobrança em 1% da sua base, sem custo, para você medir o ganho de contato antes de contratar.',
    },
}


def strip_other(html, other):
    """Remove cada elemento marcado com data-only="<other>", com tudo o que há dentro dele."""
    pat = re.compile(r'<(\w+)\b[^>]*\bdata-only="%s"[^>]*>' % other)
    removed = 0
    while True:
        m = pat.search(html)
        if not m:
            return html, removed
        tag, pos, depth = m.group(1), m.end(), 1
        inner = re.compile(r'<(/?)%s\b[^>]*>' % tag)
        while depth:
            n = inner.search(html, pos)
            assert n, 'tag sem fechamento: ' + m.group(0)[:80]
            depth += -1 if n.group(1) else 1
            pos = n.end()
        start = i = m.start()
        while i > 0 and html[i - 1] in ' \t':
            i -= 1
        if i == 0 or html[i - 1] == '\n':   # o bloco começa a linha: leva a indentação e a quebra junto
            start = i
            if html[pos:pos + 1] == '\n':
                pos += 1
        html = html[:start] + html[pos:]
        removed += 1


def sub1(pat, new, html):
    html, n = re.subn(pat, lambda _: new, html, count=1)
    assert n == 1, pat
    return html


def build(pasta, cfg):
    lens = cfg['lens']
    other = 'financeiro' if lens == 'varejo' else 'varejo'
    html = io.open(SRC, encoding='utf-8').read()
    html = sub1(r'<html lang="pt-BR" data-lens="\w+">', '<html lang="pt-BR" data-lens="%s">' % lens, html)
    html, removed = strip_other(html, other)
    html = sub1(r'<title>.*?</title>', '<title>%s</title>' % cfg['title'], html)
    html = sub1(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % cfg['desc'], html)
    html = sub1(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % cfg['title'], html)
    html = sub1(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % cfg['desc'], html)
    # a página fica uma pasta abaixo: os arquivos de fonte, script e logos sobem um nível
    html, paths = re.subn(r'''(["'(])((?:vendor|logos)/)''', r'\1../\2', html)
    out = os.path.join(BASE, pasta)
    os.makedirs(out, exist_ok=True)
    io.open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(html)
    print('%-10s %5.0f KB  %2d blocos do outro público removidos, %d caminhos ajustados' % (pasta, len(html.encode('utf-8')) / 1024, removed, paths))


if __name__ == '__main__':
    for pasta, cfg in PAGINAS.items():
        build(pasta, cfg)
