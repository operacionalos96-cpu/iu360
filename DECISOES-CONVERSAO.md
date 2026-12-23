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

Lighthouse 12, perfil de celular, servidor local com compressão (`ferramentas/servidor-gzip.py`).

A nota local oscila muito com a carga da máquina. A mesma página, sem nenhuma mudança, deu de 73 a 98 em medições seguidas.

| Página | Medições em 23/12 (versão atual) | Mediana |
|---|---|---|
| `franquias/` | 76, 70, 68, 94, 96, 97, 80, 90, 73 | 80 |
| `cobranca/` | 69, 74, 78, 73, 80, 80, 92, 98 | 79 |

Com a máquina parada: primeira pintura em 1,3 s, maior elemento em 1,5–1,6 s e tempo travado de 190–260 ms. O que derruba a nota nas medições ruins é o tempo travado, que passa de 1 s.

Referência anterior na mesma máquina: página no ar `franquias` = 30; esta branch antes dos ajustes de desempenho = 52.

O que foi feito:

1. No celular, os logos só carregam quando a faixa de clientes se aproxima da tela (antes, cerca de 25 imagens na abertura).
2. O script de logos do computador não roda mais no celular.
3. Seções fora da tela não são desenhadas até se aproximarem (`content-visibility`).
4. O número do capítulo vai escrito no HTML, e não por contador de CSS.

**Atenção:** a medida é local e sem captcha, tags e script de formulário, que são instalados pelo time da IU360. Cada um deles tira pontos. A nota que vale é a do PageSpeed com a página no ar.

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
