# Moldes do ZÊUXIS

| Arquivo | O que é | Estado |
| :-- | :-- | :-- |
| `landing_base.html` | A landing da rodada 1 sem a marca: tokens no `:root` (troque pelos do DESIGN.md), cada texto em `[PREENCHER: ...]` com `data-campo` dizendo o que é, cena genérica que acende com a rolagem, faixa de comparar opcional (`data-opcional`), passos, cartões, perguntas, chamada final | `conferir_template.py`: 96 (só os marcadores); `provar_template.mjs`: 100 |
| `post_base.html` | O carrossel da rodada 2 sem a marca: 4 slides de 1080 x 1350 (capa, problema, lista, chamada), cada linha já com o emoji do FLASH 13.14 | 96 (só os marcadores) e 100; 4 PNG de até 445 KB |
| `DESIGN_modelo.md` | DESIGN.md montado pelo `design_md.py` a partir da `landing_base.html`, com escala de espaço e componentes de exemplo | `design_md.py`: 96 (só os marcadores); lint oficial: 0 erros, 0 avisos |
| `ANIMACOES.md` | 13 receitas de movimento (entrada, recorte, linha do tempo presa à rolagem, paralaxe, barra de leitura, aparece ao rolar, sublinhado, comparar, número que conta, palavra que gira, mola em botão, piscar, faixa que corre) e o bloco de reduzir movimento | — |
| `PROMPTS_SECOES.md` | 15 tipos de seção (primeira tela, problema, como funciona, opções, preço, confiança, comparar, galeria, cardápio, produto, sobre, contato, formulário, chamada e rodapé, painel) com estrutura, perguntas, regras e o prompt pronto para ferramenta de fora | — |

Como usar um molde: copie para a pasta do projeto, troque os tokens, preencha os `[PREENCHER]`, troque a cena pela
ideia da página e rode as duas conferências com `--final` (aí o marcador esquecido reprova).

Fazer os moldes achou 3 defeitos nos scripts, corrigidos com teste: o `conferir_template.py` não via o marcador
com explicação (`[PREENCHER: ...]`); o `design_md.py montar` lia o tamanho de `.hero h1` no lugar do `h1`, não
juntava `h1,h2,h3{...}` e não entendia `font: 17px/1.6 ...`; e o lint oficial recusa a mola em `linear()` (virou o
D15 e o `mola.py --bezier`).
