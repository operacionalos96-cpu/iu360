# IU360 · Ajuste de conversão (dez/2026)

Branch: `lp/formulario-no-topo`. O `main` continua igual ao que está em produção.

## O que mudou

| Onde | Antes | Agora |
|---|---|---|
| Entrada | Tela de escolha de público | Duas páginas independentes: `franquias/` e `cobranca/` |
| Primeira tela | Título institucional, formulário no fim | Oferta no título, apoio no subtítulo e formulário visível sem rolar |
| Menu | Capítulos + menu no celular | Só logo e um botão que leva ao formulário |
| Desafios | Carrossel | 5 itens abertos |
| Quatro motivos | Abas com troca automática | 4 itens abertos |
| Grupo 360 | Só o item ativo tinha texto | Desktop: lista das 6 empresas ao lado do desenho. Celular: toque na órbita, com contador e botão "Próxima empresa" |
| Dúvidas | Clique para abrir | Mantido o clique (decisão de 23/12); no celular a primeira resposta já vem aberta |
| A diferença (celular) | Botão para alternar os lados | Dois blocos em sequência: modelo tradicional (apagado) e direto da fonte (em destaque) |
| 4 dimensões | Abas (desktop) e 4 caixas iguais (celular) | Trilha numerada de 1 a 4 no celular e no desktop, com a prova de cada passo numa caixa à parte. No desktop a esfera de partículas acompanha o passo ativo |
| Celular | Texto de 13–14px em caixas | Texto de 16–17px, linha fina no lugar de caixa, capítulo numerado |

Ofertas aprovadas em reunião:

- Franquias/varejo: "Faça o diagnóstico gratuito da sua base de dados".
- Cobrança: "Faça um teste gratuito em 1% da sua base".

Os campos do formulário e os `id` dos campos não mudaram. O restante da copy também não: só a primeira tela, os botões e o fechamento.

## Por que (e quão forte é a evidência)

| Decisão | Fundamento | Força |
|---|---|---|
| Oferta, apoio e formulário na primeira tela | Estudo de rastreamento de olhar do NN/g: 57% do tempo de leitura fica acima da dobra | Forte para atenção. Não há teste limpo de "formulário no topo"; é hipótese a medir |
| Tirar carrossel | Estudo da Universidade de Notre Dame: cerca de 1% dos visitantes clica, e 84% desses cliques ficam no primeiro item | Forte |
| Abrir o que estava escondido | NN/g: conteúdo atrás de clique é lido por menos gente, e o custo pesa mais no celular | Forte |
| Menos menu e saídas | Testes da HubSpot removendo o menu de páginas de captura melhoraram a conversão na maioria dos casos | Média (varia por página) |
| Velocidade | Deloitte/Google 2020 ("Milliseconds Make Millions"): 0,1 s a menos no celular melhorou conversão em varejo | Forte |
| Manter os campos de hoje | Número de campos não é lei: cortar campo nem sempre aumenta conversão | Fraca nos dois sentidos; revisar com dado real no mês que vem |
| Texto de 16–17px no celular | Abaixo de 16px a leitura cai e o navegador dá zoom ao tocar em campo | Convenção consolidada |

Ficou de fora por não ter base sólida: "título é lido 5× mais que o texto", cor de botão e fórmulas prontas de copy.

## Rodada de 29/12: ritmo, alinhamento e desenhos de apoio

Motivo: depois de abrir as seções, a página ficou longa e solta no celular. Pedido: menos ruído, mais clareza, harmonia e alinhamento, com foco no celular.

Tudo desta rodada está no bloco `<style id="ritmo">` do `index.html` (mais três trechos de HTML e script). Onde esta seção contradiz a tabela "O que mudou", vale esta.

Regras aplicadas no celular:

- Uma escala de espaços: 64px entre seções, 24px do cabeçalho ao conteúdo, 18px entre itens, 8px dentro do item.
- Uma escala de texto: título de seção 28–34px, título de item 19px, leitura 16px, legenda 14px, rótulo 12px.
- Um eixo só, à esquerda. Sem caixa dentro de caixa. Número só onde há sequência (as 4 dimensões).

| Onde | Antes | Agora |
|---|---|---|
| Desafios (celular) | Desenho grande em cima de cada item | Título com miniatura do desenho ao lado, texto na largura toda |
| A diferença (celular) | Dois blocos em sequência e duas listas separadas | Os dois modelos lado a lado (100 pontos cada) e 4 pares "tradicional ✕ / direto da fonte ✓" |
| Soluções, Resultados, Quatro motivos (celular) | Caixas e espaços diferentes entre si | Mesmo ritmo, linha fina no lugar de caixa, número do resultado ao lado da legenda |
| Quatro motivos, cartão 02 (desktop) | Rótulos por cima das curvas em telas estreitas | Desenho se ajusta à largura do cartão |
| Grupo 360 (desktop) | 6 empresas abertas ao lado do desenho | Uma empresa por vez: clique no círculo ou nas setas, com contador "01 / 06" |
| 4 dimensões (desktop, a partir de 1000px) | Esfera de partículas | Desenho de 100 pontos que mostra o que cada passo diz: sai da fonte, vira grade, agrupa em 4 objetivos, atualiza todo dia |

Altura da página `franquias/` no celular (375×812): de 14.164px (17,4 telas) para 11.360px (14 telas). A primeira tela não mudou.

Conferido em 29/12, em emulação:

- Celular em 360, 375 e 430px (`franquias/`) e 700px (`cobranca/`): nada sai da tela nem das caixas, sem rolagem lateral. Tema escuro conferido em 375px.
- Desktop em 1024, 1196 e 1440px: os 4 passos do desenho das dimensões, o cartão 02 e o Grupo 360. Console sem erros nas duas páginas.

Lighthouse 12 em 29/12, depois desta rodada, 3 rodadas por página e perfil, servidor local com compressão: desempenho 100, 100, 100 (`franquias/` celular), 100, 100, 100 (`franquias/` desktop), 100, 99, 100 (`cobranca/` celular), 100, 100, 100 (`cobranca/` desktop). Acessibilidade 96 no celular e 97 no desktop, boas práticas 100, SEO 100. Primeira pintura principal: 1,5 s no celular e 0,5–0,6 s no desktop.

### Letra mínima e contraste (29/12)

Motivo: uma simulação de 200 visitantes sobre as medidas reais da página (modelo com hipóteses, não dado de visitante) mostrou texto pequeno e de baixo contraste já na primeira tela. Metade do público simulado tem 45 anos ou mais.

Regra nova, nas duas versões: nenhum texto abaixo de 14px, nem os rótulos em caixa alta (ficaram em 13px numa primeira passada e subiram para 14px no mesmo dia, a pedido do Igor).

- O cinza de apoio (`--ink-3`) deixou de ser transparente: `#606060` cheio no claro (contraste de 4,4 para 5,7) e branco a 68% no escuro (de 4,2 para 5,4).
- Laranja em texto pequeno sobre fundo claro (contraste 2,1) virou grafite: chamada do público na primeira tela, categoria da empresa no Grupo 360, número das etiquetas de Soluções, números em negrito dos Quatro motivos (celular) e o link "Próxima empresa". O ponto, a seta e os números grandes seguem laranja.
- Branco sobre laranja (2,35) virou grafite sobre laranja (4,49): números da trilha das 4 dimensões e o selo "você está aqui".
- Desktop: rótulos do formulário de 12,5 para 14px, legendas dos números da primeira tela de 12 para 14px, textos de Soluções de 13,5 para 14px, rodapé de 12–12,5 para 13–14px.
- No desenho das 4 dimensões, em telas estreitas, o rótulo do meio do passo 2 desce uma linha para os três caberem.

Ficou de fora, de propósito:

- Títulos e números grandes em laranja sobre claro. Só passam no contraste mudando a cor da marca.
- Rótulos de dentro do desenho do cartão 02 dos Quatro motivos (10,5 a 12px), porque aumentar faz o texto cruzar as curvas.
- Texto grafite sobre o botão laranja: 4,49, um centésimo abaixo de 4,5. São as duas cores da marca.

Lighthouse depois deste ajuste (2 rodadas no celular e 1 no desktop por página): desempenho 100 em todas, acessibilidade 96 (celular) e 97 (desktop), boas práticas 100, SEO 100. Itens apontados por contraste em `franquias/`: de 9 para 6 no celular e de 29 para 24 no desktop. A nota de acessibilidade não muda porque os que sobram são os títulos e números em laranja e o botão.

Conferido em emulação: celular em 360 e 375px, claro e escuro, sem vazamento; desktop em 1024, 1196, 1366 e 1440px, sem texto cortado e com o formulário e os números inteiros na primeira tela em 1024×768 e 1366×768.

### Primeira tela do celular mais curta (29/12)

Motivo: o botão "Continuar" terminava em 786px. Um iPhone de 390×844 mostra perto de 664px com as barras do navegador, então o botão ficava fora da primeira tela.

- A frase "Um especialista chama você no WhatsApp para…" desceu de cima dos campos para baixo do botão. O texto é o mesmo.
- Espaços mais curtos: topo de 86 para 80px, entre campos de 14 para 10px, campos de 52 para 48px de altura (o mínimo de toque é 44), botão de 54 para 52px, título de 8,7 para 8,2% da largura.
- Medido em emulação: o botão termina em 663px (375 de largura, `franquias/`), 659px (390, `cobranca/`) e 655px (360, `cobranca/`).
- Em celulares de 667px de altura ou menos, com as barras do navegador, o botão ainda fica cortado. Para caber ali seria preciso tirar texto do topo.

### Ordem nova: Resultados depois de "A diferença" (29/12, commit separado)

Versão para os founders compararem. Está num commit só dela, então desfazer é um `git revert` desse commit.

- Ordem: Início, Desafios, A diferença, **Resultados**, 4 dimensões, Soluções, Quatro motivos, Grupo 360, Governança, Dúvidas, Contato. Antes, Resultados vinha depois de Soluções.
- Nenhum texto mudou. No celular, os números das seções foram refeitos (03 Resultados, 04 Como funciona, 05 Soluções).
- Desktop: o bloco escuro contínuo, que era Resultados + Quatro motivos, passou a ser Resultados + 4 dimensões. Quatro motivos voltou a ser um bloco inteiro, com os quatro cantos arredondados.
- Celular: ficam três blocos escuros seguidos (A diferença, Resultados, 4 dimensões). Funciona, mas pesa. Ponto para a direção criativa decidir.

Simulação de 200 visitantes (modelo com hipóteses, não é dado de visitante real; mesma semente, antes e depois):

| Chegam a Resultados | Antes | Depois |
|---|---|---|
| Celular (160 visitantes) | 14 | 38 |
| Desktop (40 visitantes) | 9 | 16 |

Em 400 repetições no celular, a faixa foi de 12–18% para 19–27%. O custo: no desktop, as 4 dimensões caem de 18 para 12 de 40. No celular ficam iguais (32 para 34 de 160). O atrito por letra pequena cai de 100 para 8 visitantes; o de contraste quase não muda (123 para 119), porque sobram os títulos em laranja.

Lighthouse depois da ordem nova (2 rodadas no celular e 1 no desktop por página): desempenho 100 em todas, acessibilidade 96 e 97, boas práticas 100, SEO 100, LCP 1,5 s no celular e 0,6 s no desktop.

Referência do desenho das dimensões: a seção de público A, B e C da LP do Listai (um desenho concreto que mostra o que a copy diz, com legenda sincronizada).

## Desempenho

Meta: 95 ou mais nas quatro notas do Lighthouse (desempenho, acessibilidade, boas práticas e SEO), no celular e no desktop.

Medição: Lighthouse 12, servidor local com compressão (`ferramentas/servidor-gzip.py`), várias rodadas seguidas por página, em 23/12.

| Página | Perfil | Desempenho em cada rodada | Acessibilidade | Boas práticas | SEO |
|---|---|---|---|---|---|
| `franquias/` | celular | 100, 100, 99, 99, 99 | 96 | 100 | 100 |
| `cobranca/` | celular | 99, 99, 100, 99, 87 | 96 | 100 | 100 |
| `franquias/` | desktop | 100, 99, 94, 100, 99, 100 | 97 | 100 | 100 |
| `cobranca/` | desktop | 100, 100, 100, 100, 99, 99 | 97 | 100 | 100 |

Antes destes ajustes, na mesma máquina e nas mesmas condições: desktop `franquias/` = 78, 72, 69, 72, 72; celular entre 73 e 99.

Duas rodadas ficaram abaixo de 95 (87 e 94). A nota local depende da carga da máquina: com outra aba animada aberta ou o OneDrive sincronizando, a mesma página cai para 70–90.

### O que derrubava a nota

O teste abre um navegador novo, "frio". Nele, cada efeito gráfico diferente da primeira tela custa de 0,2 a 0,5 s para a placa de vídeo preparar. Enquanto isso, a tela não pinta e a página fica travada. Medimos efeito por efeito:

| Efeito na primeira tela | Onde | O que foi feito |
|---|---|---|
| Desfoque atrás do logo | desktop | Liga só depois de rolar. No topo não há nada atrás do logo. |
| Vinheta e granulado de tela cheia | os dois | Entram com a classe `fx`. |
| Véu claro atrás do texto do topo | desktop | Entra junto com as partículas (classe `gl`). Ele só existe por causa delas. |
| Sombras desfocadas (formulário, botões laranja, cartões de Desafios, painel inferior) | os dois | Entram com a classe `fx`. O contorno fino de cada peça fica desde o início. |
| Partículas (WebGL) | desktop | Iniciam no primeiro gesto ou 3 s depois do carregamento. |

Quando entram: `gl` no primeiro movimento de mouse, toque, tecla ou rolagem; `fx` 0,7 s depois. Sem nenhum gesto, `gl` aos 3 s e `fx` aos 3,7 s depois do carregamento. O teste automático não faz gesto e termina antes disso. Ou seja: a nota mede a página sem esses enfeites. Para o visitante, eles aparecem no primeiro movimento.

Se a direção criativa preferir as partículas desde o primeiro instante, basta trocar a espera em `startGL` (seção 14 do script). Medido com partículas imediatas: 99, 96, 96, 85, 94.

### Outros ajustes

1. No celular, o script lia posições na abertura e forçava o navegador a montar a página dentro do próprio script (cerca de 0,1 s). As leituras agora acontecem só quando usadas.
2. No celular, os logos só carregam quando a faixa de clientes se aproxima da tela.
3. O script de logos do computador não roda mais no celular.
4. No celular, seções fora da tela não são desenhadas até se aproximarem (`content-visibility`).
5. Acessibilidade: tirados os papéis que a tag não aceita (`<article role="listitem">`, `<article role="tabpanel">`).

### O que continua abaixo de 100

- Acessibilidade (96–97): o laranja da marca (#F29300) sobre o fundo claro tem contraste 2,1. O mínimo da auditoria é 4,5. Só passa mudando a cor da marca, o que não fizemos.
- A medida é local e sem captcha, tags e script de formulário, que são instalados pelo time da IU360. Cada um deles tira pontos. A nota que vale é a do PageSpeed com a página no ar.

### Como medir sem ruído

Feche ou tire da frente qualquer aba com a landing aberta (as partículas disputam a placa de vídeo) e espere o OneDrive parar de sincronizar. Rode pelo menos 5 vezes e olhe o conjunto, não uma rodada.

## Não testado

- Envio real do formulário (a integração é do time da IU360).
- Nota no PageSpeed em produção.
- Aparelho físico: os testes foram em emulação de 375×812, 1024×768 e 1440×900.
- Rodada de 29/12: fluidez da rolagem (custo por quadro) da cena das 4 dimensões no desktop não foi medida; telas de 1920px não foram conferidas.

## Pendências de copy para a IU360 decidir

- Na página de cobrança, três textos ainda falam em "conversa de diagnóstico" (faixa dos Quatro motivos, chamada das Dúvidas e a última pergunta). A oferta da página é o teste em 1% da base.
- A página no ar tem a pergunta "Como funciona o teste gratuito em 1% da base?". A resposta precisa vir da IU360 para entrar aqui.

## Como mexer

- Edite `index.html` (ele contém os dois públicos, marcados com `data-only`).
- Rode `python ferramentas/gerar-paginas.py` para recriar `franquias/` e `cobranca/`.
- `ferramentas/ajuste-conversao.py` é só o registro de como esta mudança foi aplicada sobre o `main`. Não precisa rodar de novo.
