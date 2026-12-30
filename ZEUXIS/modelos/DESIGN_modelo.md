---
version: alpha
name: "[PREENCHER: marca]"
description: "[PREENCHER: o que é, para quem, e a sensação em 3 palavras]"
colors:
  fundo: "#0c1210"
  fundo-2: "#121b18"
  fundo-3: "#18241f"
  tinta: "#eef6f2"
  tinta-2: "#a8bab2"
  linha: "rgba(238,246,242,.12)"
  destaque: "#7be3b5"
  destaque-forte: "#a6f0cf"
  sobre-destaque: "#06130e"
  acento: "#ffd166"
  linha-forte: "#2a3a34"
  primary: "{colors.destaque}"
  on-primary: "{colors.sobre-destaque}"
  surface: "{colors.fundo}"
  on-surface: "{colors.tinta}"
  secondary: "{colors.acento}"
typography:
  headline-display:
    fontFamily: Unbounded
    fontSize: 76px
    fontWeight: 300
    lineHeight: 1.04
    letterSpacing: -.035em
  headline-md:
    fontFamily: Unbounded
    fontSize: 52px
    fontWeight: 600
    lineHeight: 1.04
    letterSpacing: -.02em
  label-lg:
    fontFamily: Unbounded
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.04
    letterSpacing: -.01em
  body-md:
    fontFamily: system-ui
    fontSize: 17px
    lineHeight: 1.6
rounded:
  md: 20px
  raio-p: 12px
motion:
  padrao:
    duration: 744ms
    timingFunction: "cubic-bezier(0.212, 0.272, 0.047, 1.125)"
spacing:
  xs: 6px
  sm: 10px
  md: 16px
  lg: 28px
  xl: 56px
components:
  page:
    backgroundColor: "{colors.fundo}"
    textColor: "{colors.tinta}"
    typography: "{typography.body-md}"
  button-primary:
    backgroundColor: "{colors.destaque}"
    textColor: "{colors.sobre-destaque}"
    typography: "{typography.label-lg}"
    rounded: "{rounded.md}"
    height: 52px
  button-primary-hover:
    backgroundColor: "{colors.destaque-forte}"
    textColor: "{colors.sobre-destaque}"
  card:
    backgroundColor: "{colors.fundo-2}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.md}"
    padding: 28px
  card-hover:
    backgroundColor: "{colors.fundo-3}"
    textColor: "{colors.tinta}"
  badge:
    backgroundColor: "{colors.acento}"
    textColor: "{colors.sobre-destaque}"
    rounded: "{rounded.md}"
  text-secondary:
    backgroundColor: "{colors.fundo}"
    textColor: "{colors.tinta-2}"
  divider:
    backgroundColor: "{colors.linha}"
    height: 1px
  divider-strong:
    backgroundColor: "{colors.linha-forte}"
    height: 1px
---

# [PREENCHER: marca] · DESIGN.md

## Overview

[PREENCHER] Em 3 linhas: o que é o produto, para quem, e a sensação que a tela passa (3 palavras da marca, da EDNA).

## Colors

- **fundo** (`#0c1210`): [PREENCHER] para que serve
- **fundo-2** (`#121b18`): [PREENCHER] para que serve
- **fundo-3** (`#18241f`): [PREENCHER] para que serve
- **tinta** (`#eef6f2`): [PREENCHER] para que serve
- **tinta-2** (`#a8bab2`): [PREENCHER] para que serve
- **linha** (`rgba(238,246,242,.12)`): [PREENCHER] para que serve
- **destaque** (`#7be3b5`): [PREENCHER] para que serve
- **destaque-forte** (`#a6f0cf`): [PREENCHER] para que serve
- **sobre-destaque** (`#06130e`): [PREENCHER] para que serve
- **acento** (`#ffd166`): [PREENCHER] para que serve
- **linha-forte** (`#2a3a34`): [PREENCHER] para que serve
- **primary** (`{colors.destaque}`): [PREENCHER] para que serve
- **on-primary** (`{colors.sobre-destaque}`): [PREENCHER] para que serve
- **surface** (`{colors.fundo}`): [PREENCHER] para que serve
- **on-surface** (`{colors.tinta}`): [PREENCHER] para que serve
- **secondary** (`{colors.acento}`): [PREENCHER] para que serve

## Typography

- **headline-display**: Unbounded 76px 300
- **headline-md**: Unbounded 52px 600
- **label-lg**: Unbounded 20px 600
- **body-md**: system-ui 17px
- Nota: headline-display: no CSS o tamanho é clamp(40px,5.6vw,76px) (o token guarda o maior)
- Nota: headline-md: no CSS o tamanho é clamp(30px,4.2vw,52px) (o token guarda o maior)

## Layout

[PREENCHER] Grade, largura máxima do texto, espaço entre blocos, o que muda no celular (390 px) e no computador (1440 px).

## Elevation & Depth

[PREENCHER] Como a profundidade aparece (sombra, vidro, camadas) e o que fica por cima de quê.

## Shapes

- **md**: 20px
- **raio-p**: 12px

## Motion & Micro-interaction

[PREENCHER] O que se mexe, quanto tempo e com que curva (mola da casa: `mola.py --css`); tudo para com prefers-reduced-motion.
- Nota: motion.padrao: no CSS é a mola `var(--mola-padrao)` (linear(), mola.py); aqui vai a cubic-bezier mais próxima (erro máximo 0.015)

## Voice & Content Strategy

[PREENCHER] Tom da marca (EDNA), como falam os botões, os erros e a tela vazia; texto ao público com a régua do FLASH.

## Components

[PREENCHER] Botão principal, botão secundário, campo, cartão, aviso: cor, canto, espaço e estados (passar o mouse, foco, desligado).

## Do's and Don'ts

- Do: ícone em SVG com a palavra ao lado; nunca emoji na tela do software.
- Do: contraste de 4,5:1 no texto (3:1 na letra grande); cor com significado sempre com ícone e texto.
- Do: todo movimento para com prefers-reduced-motion.
- Don't: janela nativa (alert, confirm, prompt); o painel fecha no X, num botão ou no Esc.
- Don't: mais de 2 famílias de letra (mais uma mono para dado, se precisar).
