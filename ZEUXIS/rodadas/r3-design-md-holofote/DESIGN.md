---
version: alpha
name: Holofote
description: "Gerenciador das páginas do Instagram (Veloce): palco escuro, luz âmbar de holofote, nada vai ao ar sem aprovação."
colors:
  palco: "#0e0c12"
  palco-2: "#16131c"
  vidro: "rgba(255,240,222,.045)"
  vidro-forte: "rgba(255,240,222,.08)"
  vidro-sobre-palco: "#19161b"
  vidro-forte-sobre-palco: "#211e22"
  linha: "rgba(255,232,205,.11)"
  tinta: "#f5eee6"
  tinta-2: "#b3a99f"
  tinta-3: "#7d746c"
  luz: "#ffc561"
  luz-forte: "#ffd88f"
  sobre-luz: "#24170a"
  ok: "#4fd6c3"
  agendado: "#8aa8ff"
  atencao: "#ff9f45"
  perigo: "#ff6680"
  ia: "#c9a2ff"
  primary: "{colors.luz}"
  on-primary: "{colors.sobre-luz}"
  surface: "{colors.palco}"
  on-surface: "{colors.tinta}"
  secondary: "{colors.ia}"
  error: "{colors.perigo}"
typography:
  headline-display:
    fontFamily: Big Shoulders Display
    fontSize: 64px
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: .01em
  headline-md:
    fontFamily: Big Shoulders Display
    fontSize: 24px
    fontWeight: 700
    lineHeight: 1.05
    letterSpacing: .03em
  label-lg:
    fontFamily: Figtree
    fontSize: 15px
    fontWeight: 600
  body-md:
    fontFamily: Figtree
    fontSize: 15px
    lineHeight: 1.5
  label-sm:
    fontFamily: Figtree
    fontSize: 12px
    fontWeight: 600
  data-md:
    fontFamily: JetBrains Mono
    fontSize: 13px
    fontWeight: 500
rounded:
  sm: 10px
  md: 12px
  lg: 18px
  full: 99px
spacing:
  xs: 6px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
motion:
  state-change:
    duration: 200ms
    delay: 0ms
    timingFunction: ease
  press:
    duration: 150ms
    delay: 0ms
    timingFunction: ease
  surface-enter:
    duration: 600ms
    delay: 0ms
    timingFunction: cubic-bezier(.2,.7,.2,1)
components:
  button-primary:
    backgroundColor: "{colors.luz}"
    textColor: "{colors.sobre-luz}"
    typography: "{typography.label-lg}"
    rounded: "{rounded.md}"
    padding: 10px
  button-primary-hover:
    backgroundColor: "{colors.luz-forte}"
  button-secondary:
    backgroundColor: "{colors.vidro-sobre-palco}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.md}"
    padding: 10px
  button-secondary-hover:
    backgroundColor: "{colors.vidro-forte-sobre-palco}"
    textColor: "{colors.tinta}"
  button-danger:
    backgroundColor: "{colors.palco-2}"
    textColor: "{colors.perigo}"
    rounded: "{rounded.md}"
    padding: 10px
  page:
    backgroundColor: "{colors.palco}"
    textColor: "{colors.tinta}"
    typography: "{typography.body-md}"
  text-secondary:
    backgroundColor: "{colors.palco}"
    textColor: "{colors.tinta-2}"
  text-hint:
    backgroundColor: "{colors.palco}"
    textColor: "{colors.tinta-3}"
  divider:
    backgroundColor: "{colors.linha}"
    height: 1px
  glass-layer:
    backgroundColor: "{colors.vidro}"
  glass-layer-hover:
    backgroundColor: "{colors.vidro-forte}"
  card:
    backgroundColor: "{colors.vidro-sobre-palco}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.lg}"
    padding: 18px
  chip-status:
    typography: "{typography.label-sm}"
    rounded: "{rounded.full}"
    padding: 3px
  chip-no-ar:
    backgroundColor: "{colors.palco-2}"
    textColor: "{colors.ok}"
  chip-agendado:
    backgroundColor: "{colors.palco-2}"
    textColor: "{colors.agendado}"
  chip-esperando:
    backgroundColor: "{colors.palco-2}"
    textColor: "{colors.atencao}"
  chip-produzindo:
    backgroundColor: "{colors.palco-2}"
    textColor: "{colors.ia}"
  chip-falhou:
    backgroundColor: "{colors.palco-2}"
    textColor: "{colors.perigo}"
  input:
    backgroundColor: "{colors.palco-2}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.md}"
    padding: 10px
---

# Holofote · DESIGN.md

## Overview

O Holofote é a mesa de trabalho de quem cuida das páginas do Instagram do dono e dos clientes da Veloce: posts,
cronograma com aprovação, Estúdio com IA e relatórios. A tela é um **palco escuro** onde a única luz forte é a
**âmbar do holofote**, usada no que pede ação. Três palavras: palco, foco, aprovação. Regra de ouro do produto, que o
desenho também mostra: nada vai ao ar sem o "Aprovar" de uma pessoa.

## Colors

- **palco** (`#0e0c12`) e **palco-2** (`#16131c`): o fundo e o fundo de painel ou janela (sempre sólido por cima da
  página; degradê com alfa deixa o texto de trás aparecer).
- **vidro** e **vidro-forte**: camadas translúcidas de cartão, chip e botão secundário (o forte é o de passar o mouse).
  **vidro-sobre-palco** e **vidro-forte-sobre-palco** são o mesmo vidro já misturado com o palco: os componentes
  usam esses dois para a conta de contraste dar certo (o lint oficial não mistura a transparência com o fundo).
- **linha**: borda de 1 px de tudo que tem caixa.
- **tinta**, **tinta-2**, **tinta-3**: texto principal, texto de apoio, e o terceiro nível (rodapé, dica, desligado).
  A tinta-3 dá **4,25:1** sobre o palco (abaixo dos 4,5:1): não serve para texto que a pessoa precisa ler, e o lint
  avisa isso de propósito no componente `text-hint`.
- **luz** (`#ffc561`) e **luz-forte**: a cor da marca. Botão principal, item ativo, foco do teclado e as lâmpadas.
  **sobre-luz** (`#24170a`) é o texto em cima dela.
- **Estados de post** (sempre com ícone e palavra, nunca só a cor): **ok** = no ar; **agendado** = na fila com
  data; **atencao** = esperando aprovação; **ia** = a IA está produzindo; **perigo** = falhou. Planejado e pausado
  usam tinta-2 sobre vidro.

## Typography

- **headline-display**: Big Shoulders Display 800, caixa alta, de 38 px no celular a 64 px (no CSS:
  `clamp(38px,5.2vw,64px)`; o token guarda o maior). Só o título da vista.
- **headline-md**: Big Shoulders Display 700, 24 px, caixa alta, espaçamento .03em. Título de cartão e de janela.
- **label-lg**: Figtree 600, 15 px. Rótulo forte e texto de botão.
- **body-md**: Figtree 15 px, entrelinha 1.5. Todo o resto.
- **label-sm**: Figtree 600, 12 px. Chips de estado e contadores.
- **data-md**: JetBrains Mono 500. Hora, número de relatório, código.

## Layout

Trilho fixo à esquerda no computador (navegação e conta), conteúdo à direita com o topo grudado (troca de conta e
relógio). Cartões em grade com 16 px entre eles; 6 colunas de números a partir de 1280 px, 3 abaixo disso, e a partir
de 760 px a navegação vira a **barra de baixo**, respeitando a área segura do celular (`env(safe-area-inset-*)`).
Texto corrido com até 64 caracteres por linha.

## Elevation & Depth

Três camadas: o palco (com um grão animado bem leve por cima), os cartões de vidro com borda de 1 px e sombra longa
para baixo (`0 24px 60px -24px`), e por cima os painéis e janelas em palco-2 sólido. O cartão tem um brilho âmbar
que segue o mouse e uma leve inclinação 3D; o botão flutuante do Dédalo é a única peça com vidro desfocado
(`backdrop-filter`).

## Shapes

- **sm** (10px): botão pequeno.
- **md** (12px): botão, campo, item da navegação.
- **lg** (18px): cartão e painel.
- **full** (99px): chip de conta, chip de estado, relógio e o botão do Dédalo.

## Motion & Micro-interaction

- **state-change** (200 ms): cor, fundo e borda ao passar o mouse.
- **press** (150 ms): o botão encolhe para 97% no toque.
- **surface-enter** (600 ms, `cubic-bezier(.2,.7,.2,1)`): os blocos da vista entram subindo 14 px, um depois do
  outro, de 60 em 60 ms.
- Vivo e discreto: o ponto verde do relógio pulsa, as lâmpadas acendem em sequência quando a IA trabalha.
- Com `prefers-reduced-motion`, as animações duram 0,001 ms, rodam uma vez só e o grão some.

## Voice & Content Strategy

Português direto, frase curta, verbo no começo do botão ("Aprovar", "Planejar", "Pedir à IA"). A tela diz o estado
do post em palavras ("Esperando aprovação", "No ar"), nunca só com cor. Erro explica o que fazer, sem código técnico na
cara da pessoa. Texto que vai ao público (legenda, comentário, Direct) segue o FLASH 13.14: um emoji no começo de
cada linha. Na tela do software, ícone em SVG.

## Components

- **button-primary** (`.btn-luz`): degradê de luz-forte para luz, texto sobre-luz, canto md, sombra âmbar. Um por
  vista, na ação principal.
- **button-secondary** (`.btn`): vidro com borda de linha; `.btn-ok` e `.btn-perigo` são as variantes com tinta
  de estado.
- **card** (`.cartao`): vidro, borda de linha, canto lg, 18 px por dentro, sombra longa.
- **chip-status** (`.estado`): canto full, borda e fundo da cor do estado a 8%–9%, ícone e palavra. As variantes
  `chip-no-ar`, `chip-agendado`, `chip-esperando`, `chip-produzindo` e `chip-falhou` levam a tinta do estado; o fundo
  do token é o palco-2, a aproximação mais escura do fundo real (para a conta de contraste não sair otimista).
- **page**, **text-secondary**, **text-hint** e **divider**: a página, os dois níveis de texto de apoio e a linha.
- **glass-layer** e **glass-layer-hover**: a camada de vidro translúcida como está no CSS, sem texto próprio.
- **input**: fundo escuro, borda de linha, canto md; no foco, a borda fica âmbar com um anel de 3 px.

## Do's and Don'ts

- Do: ícone em SVG (traço, estilo Lucide) com a palavra ao lado; nunca emoji na tela do software.
- Do: contraste de 4,5:1 no texto (3:1 na letra grande); cor com significado sempre com ícone e texto.
- Do: todo movimento para com prefers-reduced-motion.
- Do: painel e janela por cima da página com fundo sólido.
- Don't: janela nativa (alert, confirm, prompt); o painel fecha no X, num botão ou no Esc (a da senha obrigatória
  não fecha).
- Don't: usar a luz âmbar em coisa que não pede ação; ela é o holofote.
- Don't: mais de 2 famílias de letra além da mono de dado.
