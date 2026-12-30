# Moldes do ZÊUXIS v1.1

| Arquivo | O que é | Estado |
| :-- | :-- | :-- |
| `landing_base.html` | A landing com o lugar da foto em primeiro plano: tokens no `:root` (as cores saem da foto da primeira tela), primeira tela em foto cheia com título, apoio e ação, virada em foto, "como funciona" com foto ou sequência de fotos presa ao lado, opções, perguntas e chamada final. Cada texto em `[PREENCHER: ...]` com `data-campo` dizendo o que é | `conferir_template.py`: 92 e `provar_template.mjs`: 92, 0 falha (os avisos são os marcadores, a foto que falta e a fonte de fora) |
| `post_base.html` | O carrossel com foto: 4 slides de 1080 x 1350 (capa, problema, lista, chamada), a foto da cena por baixo e cada linha já com o emoji do FLASH 13.14 | 92 e 96, 0 falha (os mesmos avisos); PNG até 2 MB |
| `camera.js` | A câmera que anda dentro da foto (WebGL, sem biblioteca, 6 KB): recebe a foto e o mapa de profundidade dela. O uso está no topo do arquivo e na receita 16 | Em uso na rodada 7, conferida em seis tamanhos de tela |
| `DESIGN_modelo.md` | DESIGN.md montado pelo `design_md.py` a partir da `landing_base.html`, com escala de espaço, movimento da cena e componentes de exemplo | `design_md.py`: 96 (só os marcadores); lint oficial: 0 erros, 0 avisos |
| `ANIMACOES.md` | 16 receitas de movimento (entrada, recorte, linha do tempo na rolagem, paralaxe, barra de leitura, aparece ao rolar, sublinhado, comparar, número que conta, palavra que gira, mola em botão, piscar, faixa que corre, foto que acende, sequência de fotos, câmera dentro da foto) e o bloco de reduzir movimento | — |
| `PROMPTS_SECOES.md` | 15 tipos de seção (primeira tela, problema, como funciona, opções, preço, confiança, comparar, galeria, cardápio, produto, sobre, contato, formulário, chamada e rodapé, painel) com estrutura, perguntas, regras e o prompt pronto para ferramenta de fora | — |

Como usar um molde: copie para a pasta do projeto; **gere ou escolha a foto da cena primeiro** (seções 8.2 e 8.3 do prompt);
tire os tokens de cor dela; preencha os `[PREENCHER]`; rode as duas conferências com `--final` (aí o marcador esquecido
reprova) e ponha lado a lado com duas referências antes de mostrar.

O que saiu na v1.1, e por quê: a cena desenhada em SVG, o rótulo pequeno em cima do título, a palavra colorida e os
01, 02, 03. Eram regra da v1.0 e o Matheus reprovou o resultado ("ficou uma bosta").
