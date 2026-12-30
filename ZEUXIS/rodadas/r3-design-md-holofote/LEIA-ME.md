# Rodada 3 · DESIGN.md do Holofote · 30/12/2026

**Pedido simulado:** "Escreve o DESIGN.md do Holofote, para qualquer IA (Claude, Stitch, v0) desenhar tela nova
igual às que já existem."
**Fonte:** `/home/user/holofote/estilo.css` (o repo do Holofote foi só lido; nada mudou lá).
**Formato:** DESIGN.md do Google Labs (`google-labs-code/design.md`, Apache-2.0, versão "alpha"), lido em 30/12/2026.

## Como foi feito

1. `design_md.py montar --css estilo.css --nome Holofote --mapa primary=--luz,surface=--palco,...` tirou 41 tokens
   do CSS (cores das variáveis, letras do h1, h2, h3 e body, canto) e escreveu as 10 seções com `[PREENCHER]`.
2. Lendo o CSS por inteiro, o ZÊUXIS completou o que a máquina não vê: escala de espaço (6, 8, 12, 16, 20 px, a que
   o CSS usa), movimento (200 ms nas cores, 150 ms no toque, 600 ms com `cubic-bezier(.2,.7,.2,1)` na entrada),
   cantos (10, 12, 18 e 99 px), componentes (botões, cartão, chips de estado, campo) e o texto das seções.
3. Duas conferências: a nossa (`design_md.py conferir --final`) e a oficial (`@google/design.md` 0.5.0, rodando de
   `/tmp/fora`, fora do repo, instalado com `--ignore-scripts`).

| Passo | `design_md.py conferir` | Lint oficial (`lint`) |
| :-- | :-- | :-- |
| Montado pelo script | 96/100, 1 aviso (29 `[PREENCHER]`) | 0 erros, 0 avisos |
| Completo, 1ª versão | 100/100 | 0 erros, **12 avisos** |
| Completo, final | 96/100, **1 aviso de propósito** | 0 erros, **1 aviso, o mesmo** |

## O que o lint oficial ensinou (e virou regra nossa)

- **Contraste por componente:** o oficial mede o texto sobre o fundo de cada componente; o nosso só media pares
  `on-X` sobre `X`. Virou o **D13** do `design_md.py`, melhor que o original: o oficial não mistura a transparência
  com o fundo (deu 1,03:1 para tinta sobre vidro, que de verdade é 15,6:1). O nosso mistura com o `surface`.
  No arquivo, os componentes usam `vidro-sobre-palco` (`#19161b`) e `vidro-forte-sobre-palco` (`#211e22`), o vidro
  já misturado, e as cores translúcidas originais ficam no `glass-layer`.
- **Cor que nenhum componente usa:** virou o **D14** (um aviso só, com a lista; os papéis `primary`, `surface`,
  `error`... ficam de fora).
- Com isso o ZÊUXIS não depende do pacote npm para conferir um DESIGN.md: o lint oficial segue como segunda opinião.

Testes do `design_md.py`: 20 de 20.

## Achados no Holofote (para o Thomas, quando o Matheus quiser; nada foi mudado)

| # | Achado | Onde | Régua |
| :-- | :-- | :-- | :-- |
| 1 | A `tinta-3` (`#7d746c`) dá **4,25:1** sobre o palco e é usada em texto de 12 px (`.aviso-exemplo`) | `estilo.css` | WCAG 4,5:1 |
| 2 | Campo com letra de **15 px**: o iPhone dá zoom ao tocar | `estilo.css`, linha 487 | Thomas 16.1 (16 px) |
| 3 | Botão `.btn` com 14 px e 10 px de folga dá uns **37 px** de altura; `.btn-peq` uns 31 px (medido pelo CSS, sem regra própria para o celular) | `estilo.css`, linhas 81 e 88 | Thomas 16.1 (44 px) |
| 4 | Rótulo da barra de baixo com **10,5 px** | `estilo.css`, linha 385 | piso de 12 px |

O que já está certo e entrou no DESIGN.md como regra: painel por cima com fundo sólido, foco âmbar no campo,
`prefers-reduced-motion` que para o grão, o pulso e as lâmpadas, estado de post sempre com ícone e palavra.

## Arquivos

- `DESIGN.md`: o arquivo final (115 tokens). Vai na raiz do repo do Holofote quando o Matheus quiser.
- `tokens.css`: as variáveis CSS que saem dele (`design_md.py css DESIGN.md`).

## Como repetir

```
python3 ZEUXIS/scripts/design_md.py conferir ZEUXIS/rodadas/r3-design-md-holofote/DESIGN.md --final
# segunda opinião (pacote fora do repo, sem scripts de instalação):
node /tmp/fora/designmd-cli/node_modules/@google/design.md/dist/index.js lint DESIGN.md
```
