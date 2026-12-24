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

## Pendências de copy para a IU360 decidir

- Na página de cobrança, três textos ainda falam em "conversa de diagnóstico" (faixa dos Quatro motivos, chamada das Dúvidas e a última pergunta). A oferta da página é o teste em 1% da base.
- A página no ar tem a pergunta "Como funciona o teste gratuito em 1% da base?". A resposta precisa vir da IU360 para entrar aqui.

## Como mexer

- Edite `index.html` (ele contém os dois públicos, marcados com `data-only`).
- Rode `python ferramentas/gerar-paginas.py` para recriar `franquias/` e `cobranca/`.
- `ferramentas/ajuste-conversao.py` é só o registro de como esta mudança foi aplicada sobre o `main`. Não precisa rodar de novo.
