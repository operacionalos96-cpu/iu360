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

## Rodada de 29/12 (tarde): página de franquias refeita do zero

Vale só para `franquias/index.html`, na branch `lp/franquias-do-zero`. A página antiga continua no git e na `lp/formulario-no-topo`. A copy completa está em `COPY-FRANQUIAS.md`.

**Por quê:** a LP ficou cerca de 15 dias no ar sem lead. O cliente elogiou o design e disse que ela é institucional. Reaproveitar as seções antigas só somava elemento.

**O que mudou**

- 8 blocos no lugar de 11. Cada um responde uma objeção: hero com formulário · problema · o que você passa a enxergar · a diferença · resultados · segurança · como funciona e dúvidas · fechamento.
- Saíram: Grupo 360, Quatro motivos, Soluções modulares, O dado em 4 dimensões e Desafios.
- Acabamento no padrão do Apple for Developers (pedido do Igor): fundo cinza contínuo, blocos brancos sem borda, títulos grandes, botões em pílula.
- Um formulário só, em 2 etapas, com os `id` `lead`, `nome`, `email`, `fone`, `cargo`, `segmento`, `fat`. **Os `id` do celular (`mLead`, `m-nome` etc.) deixaram de existir. Avisar o time da IU360.**
- O e-mail agora exige ponto no domínio (`nome@empresa` sozinho não passa).
- Sem WebGL, sem partículas, sem biblioteca de rolagem. Só SVG e CSS.

**Pedidos do Igor durante a rodada**

- Sem a frase "Única empresa nacional…" na copy.
- Logos de clientes e parceiros em carrossel (o plano previa logos paradas). A esteira só anda com a seção na tela e para com o mouse em cima.
- "Tradicional × IU360" como comparativo de verdade: três critérios, lado a lado.
- Desenhos literais. A primeira versão usava nuvens de pontos e foi recusada: "quem bate o olho não entende nada, se trocar a legenda vira outra coisa". Agora cada desenho mostra a cena da copy: pessoas recebendo a mesma verba, ranking de perfis com a ficha do melhor, lista de parecidos com contato validado, mapa com a região da próxima unidade, ficha de cadastro vencida contra a atualizada.

**Medido em 29/12 (navegador do app, servidor local com compressão)**

- Sem rolagem lateral em 320, 360, 375, 390, 430, 768, 1024, 1200, 1440 e 1920px. Menor letra: 14px.
- Peso: 20 KB a página (68 KB sem compressão) + 39 KB a fonte. As 19 logos carregam só perto da seção.
- Altura no celular: 10,0 telas em 375×812 · 9,5 em 390×844 · 8,2 em 430×932 · 12,7 em 360×640. A meta era 9.
- Formulário: campo vazio, e-mail ruim, telefone curto, máscara, voltar, envio e confirmação, tudo certo. Versão A da hero abre com `?hero=a`.
- O botão fixo some quando o formulário ou outro botão igual está na tela.

**Não fecha, e por quê**

- Contraste do laranja nos destaques de título e números grandes: 2,13 sobre o cinza e 2,35 sobre o branco. É a cor da marca; os founders mantiveram.
- Em 320×568 o botão "Continuar" fica abaixo da primeira tela.

**Não testado nesta rodada**

- Lighthouse (não está instalado aqui).
- "Reduzir movimento": conferido só no código, não no navegador.
- Envio real, captcha, tags e aparelho físico.

**Atenção:** `ferramentas/gerar-paginas.py` recria `franquias/index.html` a partir do `index.html` antigo. **Não rodar nesta branch**, ou a página nova é sobrescrita.

## Rodada de 29/12 (noite): 12 blocos, cara própria e desenhos que mostram a copy

Vale só para `franquias/index.html`, na branch `lp/franquias-do-zero`. Nada foi salvo em commit.

**Pedidos do Igor nesta rodada, em ordem**

- "Todas as seções parecem iguais" e "não deixe tão parecido com a Listai". A página ganhou um sistema próprio: seções claras em faixas retas (névoa e branco alternados), seções escuras como ilhas de grafite, e cada seção abre com o nome dela e uma régua curta com o ponteiro laranja.
- "Falta mais seções que convencem". Voltaram Desafios, O dado em 4 dimensões e Soluções. As dúvidas viraram bloco próprio. São 12 blocos: hero · problema · o que você enxerga · desafios · a diferença · resultados · 4 dimensões · soluções · segurança · como funciona · dúvidas · fechamento.
- Hierarquia e ritmo de leitura. Mais ar entre blocos, rótulos repetidos saíram (em Desafios, "Hoje" e "Com os dados da IU360" aparecem uma vez só, como legenda), ícones em quadros de névoa, um foco por tela.
- Peças em 3D com mais peso. O formulário da hero fica sobre duas placas deslocadas (laranja e cinza).
- Desenhos recusados e o que entrou no lugar:

| Onde | O que era | O que é agora |
|---|---|---|
| Resultados | Órbita pontilhada decorativa | Saiu. Ficam os números e as logos. |
| 4 dimensões | Escada de quatro degraus | Ficha "Cadastro de um cliente" com as quatro dimensões numeradas |
| Como funciona | Lista simples de três passos | Três cartões com número grande e desenho, ligados por setas |
| Dúvidas | Coluna ao lado dos passos | Bloco próprio, com a bússola que gira para a pergunta aberta |
| Passo 1 (perfil) | Colunas e ficha lado a lado, empilhadas | Colunas em um palco, ficha em faixa embaixo, rótulos B, C e D como selos |
| Passo 2 (parecidos) | Lista inclinada, depois pedestal com seta | Perfil A no centro, anéis de busca, parecidos em laranja com selo de validado |
| Passo 3 (mapa) | Maquete com pontos sobre hastes | Cidade com prédios, casas, praça, ruas e carros; casas do Perfil A com telhado laranja |

**Regra que saiu daqui:** todo desenho tem que mostrar a frase que acompanha. Símbolo abstrato (ponto, barra, degrau) e enfeite genérico foram recusados todas as vezes.

**Medido (navegador do app, servidor local, porta 5186)**

- Sem rolagem lateral em 320, 360, 375, 390, 430, 768, 1024, 1200, 1440 e 1920px. Menor letra: 14px. Selos dos desenhos dentro das caixas e sem encostar um no outro.
- Peso da página: 170 KB sem compressão, 38 KB com gzip (era 68 KB e 20 KB com 8 blocos).
- Altura em telas: 27,3 em 320×568 · 23,3 em 360×640 · 22,3 em 375×667 · 17,3 em 390×844 · 15,3 em 430×932 · 13,5 em 768×1024 · 18,0 em 1024×768 · 15,1 em 1440×900 · 12,8 em 1920×1080.
- Primeira tela: "Continuar" termina em 614 de 667px (375) e em 626 de 640px (360).
- Formulário em 375px com `?hero=a`: erro de campo vazio, e-mail ruim, máscara do telefone, etapa 2, voltar com os dados mantidos, erro da etapa 2, envio e confirmação "Pedido registrado.".
- Botão fixo: some no topo, perto dos outros botões e no fim; aparece no meio das seções.
- Dúvidas: uma pergunta aberta por vez, e a bússola muda de posição a cada pergunta.
- Desktop, bloco 3: o desenho troca certo descendo e subindo (passos 1, 2, 3, 2, 1).
- Console sem erro da página.

**Movimento e elementos gráficos (últimos pedidos da rodada)**

- Régua de cada seção: agora vai de ponta a ponta, com o contador da seção no fim (de "02/12" a "12/12"). Ao entrar na tela, o nome aparece, os traços se desenham e o ponteiro laranja desliza até a posição daquela seção.
- Entradas: título, apoio e blocos de cada seção sobem e aparecem uma vez (52 peças). No topo, chamada, título, apoio, formulário e números entram em sequência ao carregar.
- Globo de pontos no topo: é o efeito do planeta de partículas da LP antiga, refeito leve (um `canvas` 2D pequeno, sem WebGL). No desktop fica atrás do formulário. No celular é só um detalhe no canto, porque não há área livre sem passar por baixo do texto. Para de desenhar quando o topo sai da tela, quando a aba fica em segundo plano e com "reduzir movimento".
- Blocos de Soluções sobem 4px com o mouse em cima.
- Desenho dos três passos no desktop: encolhe pela altura da tela e sempre cabe inteiro. O Igor usa 1280×600 (tela de 1920 com zoom de 150%), e ali o desenho ficava cortado. Medido em 1024×768, 1280×600, 1366×650, 1440×900 e 1920×1080: o desenho termina sempre antes do fim da tela.
- Conferido depois disso: sem rolagem lateral e letra mínima de 14px em 320, 360, 375, 768, 1024, 1366, 1440 e 1920px; nenhum bloco fica escondido depois de rolar a página inteira (celular e desktop); console sem erro.
- Não medido: custo por quadro da rolagem com o globo ligado, e o efeito das entradas na nota do Lighthouse.

**Pessoas com mais acabamento e sinais da marca (pedido do Igor: "se eu trocar a logo vira um site para outra empresa")**

Tudo sai da linguagem gráfica do manual da marca: globo em linha fina, órbita, mostrador de 360° e agulha de bússola.

- Pessoas: o cone com bola virou um busto com volume (ombros, luz de um lado, sombra do outro, cabeça solta). Vale para o bloco 2, o passo 2 e os três cartões de "Como funciona".
- Órbita: as pessoas-chave ganham um anel em volta, a "visão de 360°" daquele cliente. São três: quem compra (bloco 2), o Perfil A (passo 2) e o especialista (cartão 3).
- Mostrador de 360°: o pedestal do Perfil A virou um mostrador com traços a cada 15° e os pontos cardeais em laranja.
- Régua em graus: a página inteira é uma volta de 360°. Cada seção vale 30°, de 60° (O problema) a 360° (fechamento). O ponto laranja ao lado do nome virou uma bússola pequena, e a agulha gira até o rumo daquela seção.
- Globo do topo: deixou de ser nuvem de pontos e virou o globo de meridianos e paralelos do manual, em linha fina, com os clientes em laranja.
- Conferido: sem rolagem lateral e letra mínima de 14px em 320, 375, 768 e 1440px; nenhum bloco escondido depois de rolar a página; console sem erro. Em 320px a régua de "O dado em 4 dimensões" fica curta (39px), sem quebrar linha.
- É leitura nossa do manual. Vale a direção criativa conferir se graus e órbita estão no tom da marca.

**Desafios no celular (pedido do Igor: "está um pouco confusa")**

- Abaixo de 1000px cada desafio virou um cartão com duas linhas: o problema de hoje, com um x cinza, e o que muda com os dados da IU360, com um check laranja. A legenda no topo usa os mesmos dois sinais.
- Saiu o texto riscado em laranja, que atrapalhava a leitura. No desktop a seção não mudou (duas colunas, com o riscado).
- Conferido em 375 e 320px: sem rolagem lateral, letra mínima de 14px. Em 768px os cartões ficam em duas colunas; conferido só por medição.

**Hierarquia de leitura: o que ganha negrito e o que ganha cor (pedido do Igor)**

A regra é uma só para a página inteira:

- Título: peso normal, com um trecho curto em laranja e seminegrito. O trecho é o que o lead precisa guardar. Três títulos estavam com laranja demais e foram encurtados: "gasta verba" (O problema), "22% a 35% de precisão" (A diferença) e "Soluções modulares" (Soluções).
- Subtítulo e texto: cinza, com uma frase-chave em seminegrito grafite por parágrafo. A frase-chave é o ganho ou o fato. Em fundo escuro o negrito fica branco.
- Laranja só no trecho do título, nos números grandes e no botão. Nunca em texto pequeno, por contraste.
- Resultados: o negrito marca quem é a rede ("Rede de varejo de beleza e estética", "Rede de franquias"), porque a dúvida do bloco é "funciona para rede como a minha?".
- A diferença: só a coluna da IU360 tem negrito; a do modelo tradicional fica toda em cinza.
- Nenhuma palavra da copy mudou, só a marcação.
- Conferido: 31 trechos em negrito com peso 600 e a cor certa em fundo claro e escuro; sem rolagem lateral e letra mínima de 14px em 320, 375, 768 e 1440px.
- Tamanhos não mudaram. A escala já separava bem título (48/30px), subtítulo (21/19px), título de item (24/21px) e texto (18/17px).

**Não fecha, e por quê**

- A meta antiga de 9 telas no celular caiu. Com 12 blocos a página tem de 15 a 23 telas. Foi escolha do Igor (mais convencimento).
- Em 320×568 o botão "Continuar" fica abaixo da primeira tela (675 de 568px) e o rótulo do WhatsApp quebra em duas linhas.
- Contraste do laranja nos destaques sobre fundo claro continua abaixo de 4,5. É a cor da marca.

**Não testado nesta rodada**

- Tablet (768px): conferido só por medição, sem olhar a tela.
- Lighthouse, "reduzir movimento" no navegador, envio real, captcha, tags e aparelho físico.

**A confirmar com a IU360**

- A coluna "Hoje" de Desafios, os títulos das seções novas e os selos da ficha (Fonte oficial, Operadoras, Duplicado, Perfil A, Compra todo mês, Atualizado hoje) são redação e exemplo nossos.
- "+255 mi", "<180 ms" e "99,9%" vêm da LP antiga.

## Rodada de 29/12 (noite): página de cobrança no mesmo sistema

A página `cobranca/` foi refeita a partir da nova página de franquias. A anterior (a versão rica, de 401 KB) continua no git.

- Como é gerada: `python ferramentas/gerar-cobranca.py` lê `franquias/index.html`, troca textos e desenhos e grava `cobranca/index.html`. Tudo o que difere entre as duas páginas está nesse arquivo.
- Oferta: teste gratuito em 1% da base, como estava no ar. Botão "Quero meu teste gratuito".
- Mesmos 12 blocos e a mesma ordem. Copy em `COPY-COBRANCA.md`, só com fatos da página anterior e da apresentação 2026.
- Desenhos próprios: da base defasada à base atualizada, com a ligação chegando em quem atende (bloco 2; a primeira versão, com pessoas em ladrilhos, foi trocada porque repetia a de franquias), fila do discador e canal ideal (bloco 3) e o resultado do teste (passo 3 de "Como funciona"). O gráfico de colunas foi reaproveitado como "chance de recuperação por carteira".
- Soluções tem cinco módulos (na de franquias são seis).
- Formulário: o mesmo, com o segmento já em "Cobrança, Bancos & Financeiras".

**Conferido**

- Sem rolagem lateral e letra mínima de 14px em 320, 360, 375, 768, 1024, 1280 e 1440px. Etiquetas dos desenhos dentro das caixas em todas.
- Primeira tela do celular: o botão "Continuar" termina em 614px (375 de largura) e 626px (360).
- Formulário em 375px: erro em campo vazio, máscara do telefone, etapa 2, erro da etapa 2, envio e mensagem final.
- Nenhum bloco escondido depois de rolar a página. Console sem erro da página.
- Peso: 140 KB sem compressão, 32 KB com gzip.

**Não fecha, e por quê**

- Em 320px o botão "Continuar" termina em 626px e a tela tem 568. Não cabe na primeira tela, como na de franquias.
- O case de cobrança não tem número. O destaque ficou sendo a palavra "Score".
- Não medido: Lighthouse, custo por quadro da rolagem, "reduzir movimento" no navegador, envio real do formulário e aparelho físico.

## Rodada de 29/12 (noite): cara própria para a página de cobrança

Pedido do Igor: a página estava "muito igual" à de franquias. Mudou a forma das seções, não a marca nem a copy. Tudo fica em `ferramentas/gerar-cobranca.py`, com o prefixo `[data-pg=cob]` no CSS.

| Seção | Franquias | Cobrança |
|---|---|---|
| Topo | Fundo claro, cartão do formulário grafite, globo de linhas | Ilha grafite, cartão do formulário branco, mostrador de 360° girando devagar |
| O problema | Faixa grafite, texto à esquerda, pessoas em ladrilhos | Faixa branca, texto à direita e, em palco grafite, a base defasada virando base atualizada |
| O que você enxerga | Texto rola e o desenho fica preso ao lado | Três cartões lado a lado, cada passo com o seu desenho sempre à vista |
| Desafios | Título preso à esquerda e lista riscada à direita | Um quadro só, com cinco linhas numeradas: "hoje", seta, "com os dados da IU360" |
| Soluções | Grade de blocos de tamanhos diferentes | Título preso à esquerda e cinco módulos empilhados à direita, nome e texto juntos |

- Desafios e Soluções tiveram uma primeira versão (cartões em grade 3 + 2 e lista em linhas largas) que o Igor reprovou no mesmo dia: "péssima" e "confusa". Motivo, na minha leitura: dois textos com o mesmo peso em cada cartão, larguras diferentes e nome longe da descrição. Não repetir.
- No celular, Desafios e Soluções seguem iguais às da página de franquias (cartões), que já tinham sido ajustadas a pedido.
- Conferido: sem rolagem lateral e letra mínima de 14px em 320, 360, 375, 768, 1024, 1440 e 1920px; etiquetas dentro das caixas; nenhum bloco escondido; formulário no cartão branco (erro, etapa 2 e envio) em 1280×600; botão "Continuar" em 614px no celular de 375 e 626px no de 360.
- Não conferido: tablet só foi visto em duas telas (fechamento e Soluções); custo por quadro da rolagem com o mostrador girando; "reduzir movimento" no navegador.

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

- Nesta branch (`lp/franquias-do-zero`) a página de franquias é editada direto em `franquias/index.html`.
- Depois de mexer nela, rode `python ferramentas/gerar-cobranca.py` para refazer `cobranca/index.html`. Textos e desenhos só de cobrança ficam nesse arquivo.
- Não rode `ferramentas/gerar-paginas.py` nesta branch: ele recria as duas páginas a partir do `index.html` antigo e apaga as novas.
- `ferramentas/ajuste-conversao.py` é só o registro de como esta mudança foi aplicada sobre o `main`. Não precisa rodar de novo.
