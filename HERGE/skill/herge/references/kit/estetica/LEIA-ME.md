# kit/estetica — a estética do medo (HERGÉ v1.11, 18/12/2026)

Ferramentas em Python (pycairo + numpy + scipy + Pillow) para desenhar o vídeo **por código, sem gerador de imagem**, nos dois estilos que o Matheus aprovou para terror no O Rochedo (18/12/2026): o **papel 2D** do EP. 1 v3 (*"ficou bem mais aterrorizante que todos os outros"*) e a **pintura sombreada** dos quadros conceituais. Método e regras na seção 8.23 do `HERGE_v1_11.md`; aqui é só o uso.

| Arquivo | O que faz |
| :---- | :---- |
| `papel.py` | Estilo PAPEL 2D. Paleta do ícone da página (navy `#0f1522`, vermelho `#c0321b`, laranja `#e0672a`, âmbar `#f0a04a`, creme `#efd9a8`), pincel com borda raspada (`brush`, `strokes_fill`), raios, `toned` (forma com lado aceso e lado na sombra), textura de papel sujo e `post()` (papel + fibra puxada pro navy + vinheta + grão). |
| `boneco.py` | Os 8 bonecos 2D do O Rochedo (molde reusável: cabeça, cabelo, boné, gorro, óculos, barba, roupa), `character()` corpo inteiro e `bust()` busto, com `Luz('half')` (meia-luz) e `Luz('rim')` (contraluz). O olho do lado escuro tem o MESMO tamanho, só apagado (correção do Matheus de 18/12/2026: "um olho tá pequenininho, parece uma sombra jogada"). |
| `noite.py` | `Noite`: o escuro por cima da cena, com furos onde tem luz e luz quente SOMADA nos furos (`hole`, `cone`), mais `light()` para LED colorido sem furar. `beam()` desenha o facho no ar. `motes()` solta fiapos de papel subindo na frente de tudo (a tela nunca fica parada). |
| `pintura.py` | Estilo PINTURA SOMBREADA. Paleta (preto `#04060b`, sombra `#1a120d`, cobre `#b8631f`, âmbar `#e8932f`, ouro `#ffc45a`, quente `#ffe7a8`, vermelho `#d8261a`, verde-mar `#6fd6bf`), `glow`, `rays`, `star` (o flash), `facets` (pedra e papel dobrados em facetas), `scratch` (pincel raspado), `brushstroke`, e `post()` (riscos de pincel nos meios-tons acesos + papel sujo + vinheta). |
| `rosto.py` | RETRATO PINTADO: o rosto vira relevo (testa, órbita, nariz, maçã, boca, queixo, rugas pela idade), cabelo, orelha, pescoço, roupa e acessórios viram volumes, e uma luz de verdade pinta (faixas de pincel, brilho molhado no olho e na boca, contraluz só na borda, luz de preenchimento fria). Expressão por números (`EXPR`: neutro, firme, calma, medo, grito, desconfiado, tenso, pasmo, triste). `cena()` + `volume()` + `iluminar()` pintam qualquer forma solta (a criatura, um objeto) com a mesma luz. |
| `sil.py` | SILHUETA (18/12/2026, depois do *"ficou um buraco branco no meio da silhueta"*): a forma é uma mancha só (cada pedaço preenchido sozinho, nunca fura), com borda acesa fina do lado de cada luz e halo leve por fora (`desenha`, `render`, `sprite` para o que mexe). Peças: `osso` (membro que afina), `contorno` (forma suave), `fio` (mecha, dedo). Formas prontas: `coisa` (a criatura de perfil, magra e corcunda, olhando pra direita), `pessoa_frente` (em pé contra a luz), `sentado_perfil`, `andando_perfil` (com a lanterna; devolve a ponta para o facho). |
| `pintar.py` | Versão anterior do retrato (infla o boneco 2D do `boneco.py`); fica para comparação. Para rosto, use o `rosto.py`. |
| `testar.py` | Confere os módulos (retrato dos 8 personagens em 3 expressões, volume com luz, noite, pós). `python3 HERGE/kit/estetica/testar.py` → `0 falha(s)`. |

## Uso rápido

```python
import sys; sys.path.insert(0, 'HERGE/kit/estetica')
import cairo, numpy as np, boneco as B, pintura as Q, rosto as RS, noite as N

s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
Q.src(c, Q.BLACK); c.paint()                                     # fundo quase preto
# retrato com a lanterna por baixo, à direita (o susto clássico): posição em "rostos" (1 = largura do rosto)
img, ox, oy = RS.retrato(B.HELENA, U=470, ex='firme', hf=4.3, cloth_dark=0.45,
                         luz=dict(pos=(0.7, 1.0, 0.75), fall=1.5, rim=(-1, 0.1), rim_col='#ff2a14'))
RS.colar(c, img, ox, oy, 540, 640)                               # centro da linha dos olhos em (540, 640)
Q.glow(c, 930, 1960, 760, Q.AMBER, 0.38)                         # a luz que sobe do pé do quadro
s.flush(); Q.post(np.ndarray((1920, 1080, 4), np.uint8, s.get_data())); s.mark_dirty()
s.write_to_png('quadro.png')
```

Criatura ou objeto: `T, P = RS.cena(1080, 1920)`, um `RS.volume(T, P, desenho, cor, ks=brilho)` por peça (de trás pra frente), e `camada = RS.iluminar(T, P, dict(pos=(x, y, z), ref=(x0, y0), fall=px, rim_w=6))` em pixels; cole a camada com `set_source_surface`.

## Custos e cuidados

- Retrato a U=470 leva ~3 s; o elenco de 8 a U=180 leva ~3 s. O `post()` faz cache dos riscos e do papel em `_*.npy` na própria pasta (ignorado pelo git).
- No vídeo, pinte cada personagem UMA vez por expressão e reuse a camada (recorte em camadas, como a abertura do RE Village); só boca, olho e sobrancelha mudam por quadro.
- Legenda, hora da câmera e qualquer texto de interface ficam FORA da faixa de 52% a 70% da altura (a faixa da legenda).
