---
version: alpha
name: "[PREENCHER: marca]"
description: "[PREENCHER: o que é, para quem, e a sensação em 3 palavras]"
colors:
  fundo: "#101216"
  fundo-2: "#1d2127"
  claro: "#ece7de"
  tinta: "#f3f0ea"
  tinta-2: "#c0c2c8"
  sobre-claro: "#1b1a18"
  sobre-claro-2: "#565049"
  linha: "rgba(243,240,234,.2)"
  destaque: "#f0b75a"
  destaque-forte: "#f8cd84"
  sobre-destaque: "#1b1408"
  primary: "{colors.destaque}"
  on-primary: "{colors.sobre-destaque}"
  surface: "{colors.fundo}"
  on-surface: "{colors.tinta}"
typography:
  headline-display:
    fontFamily: Figtree
    fontSize: 88px
    fontWeight: 700
    lineHeight: 1.02
    letterSpacing: -.03em
  headline-md:
    fontFamily: Figtree
    fontSize: 60px
    fontWeight: 700
    lineHeight: 1.06
    letterSpacing: -.03em
  body-md:
    fontFamily: Figtree
    fontSize: 18px
    lineHeight: 1.55
  label-lg:
    fontFamily: Figtree
    fontSize: 17px
    fontWeight: 700
    lineHeight: 1.1
rounded:
  md: 14px
motion:
  cena:
    duration: 3400ms
    timingFunction: "cubic-bezier(0.45, 0, 0.55, 1)"
  padrao:
    duration: 744ms
    timingFunction: "cubic-bezier(0.212, 0.272, 0.047, 1.125)"
spacing:
  xs: 6px
  sm: 14px
  md: 24px
  lg: 36px
  xl: 72px
  xxl: 110px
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
    height: 56px
  button-primary-hover:
    backgroundColor: "{colors.destaque-forte}"
    textColor: "{colors.sobre-destaque}"
  panel:
    backgroundColor: "{colors.fundo-2}"
    textColor: "{colors.tinta}"
    padding: 24px
  light-section:
    backgroundColor: "{colors.claro}"
    textColor: "{colors.sobre-claro}"
  light-section-secondary:
    backgroundColor: "{colors.claro}"
    textColor: "{colors.sobre-claro-2}"
  text-secondary:
    backgroundColor: "{colors.fundo}"
    textColor: "{colors.tinta-2}"
  divider:
    backgroundColor: "{colors.linha}"
    height: 1px
---

# [PREENCHER: marca] · DESIGN.md

## Overview

[PREENCHER] Em 3 linhas: o que é o produto, para quem, e a sensação que a tela passa (3 palavras da marca, da EDNA).

## Colors

- **fundo** (`#101216`): [PREENCHER] para que serve
- **fundo-2** (`#1d2127`): [PREENCHER] para que serve
- **claro** (`#ece7de`): [PREENCHER] para que serve
- **tinta** (`#f3f0ea`): [PREENCHER] para que serve
- **tinta-2** (`#c0c2c8`): [PREENCHER] para que serve
- **sobre-claro** (`#1b1a18`): [PREENCHER] para que serve
- **sobre-claro-2** (`#565049`): [PREENCHER] para que serve
- **linha** (`rgba(243,240,234,.2)`): [PREENCHER] para que serve
- **destaque** (`#f0b75a`): [PREENCHER] para que serve
- **destaque-forte** (`#f8cd84`): [PREENCHER] para que serve
- **sobre-destaque** (`#1b1408`): [PREENCHER] para que serve

## Typography

- **headline-display**: Figtree 88px 700
- **headline-md**: Figtree 60px 700
- **body-md**: Figtree 18px
- Nota: headline-display: no CSS o tamanho é clamp(40px,5.4vw,88px) (o token guarda o maior)
- Nota: headline-md: no CSS o tamanho é clamp(32px,4vw,60px) (o token guarda o maior)

## Layout

[PREENCHER] Grade, largura máxima do texto, espaço entre blocos, o que muda no celular (390 px) e no computador (1440 px).

## Elevation & Depth

A profundidade vem da foto da cena, não de sombra em cartão. [PREENCHER] Qual foto faz a cena, onde fica a parte calma para o texto, e o véu (cor do fundo, até onde vai).

## Shapes

- **md**: 14px

## Motion & Micro-interaction

A cena começa com um giro da roda e toca sozinha (`motion.cena`); o que segue a rolagem desliza até o lugar em uns 0,2 s. Botão e entrada usam `motion.padrao` (a mola da casa, `mola.py --css`). Tudo para com prefers-reduced-motion. [PREENCHER] O que se mexe nesta página.


## Voice & Content Strategy

[PREENCHER] Tom da marca (EDNA), como falam os botões, os erros e a tela vazia; texto ao público com a régua do FLASH.

## Components

[PREENCHER] Botão principal, botão secundário, campo, cartão, aviso: cor, canto, espaço e estados (passar o mouse, foco, desligado).

## Do's and Don'ts

- Do: ícone em SVG com a palavra ao lado; nunca emoji na tela do software.
- Do: contraste de 4,5:1 no texto (3:1 na letra grande); cor com significado sempre com ícone e texto.
- Do: todo movimento para com prefers-reduced-motion.
- Do: a cena é foto do cliente ou imagem gerada hiper-realista; as cores saem dela.
- Don't: desenho chapado, 3D em código ou mascote pousado na foto; rótulo pequeno em cima do título; 01, 02, 03 nas seções.
- Don't: janela nativa (alert, confirm, prompt); o painel fecha no X, num botão ou no Esc.
- Don't: mais de 2 famílias de letra (mais uma mono para dado, se precisar).
