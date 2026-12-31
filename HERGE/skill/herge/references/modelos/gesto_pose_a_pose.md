# Gesto pose a pose: os dois pedidos ao gerador de imagem (HERGÉ v1.22, 8.34)

**Aprovado pelo Matheus em 31/12/2026** (*"Movimentação perfeita"*), com desenhos do ChatGPT. Dois pedidos por gesto, três desenhos em cada um. O porquê de
cada regra e os tempos estão em `../kit/movimento/GUIA_CORPO_E_BRACOS.md`; quem monta é o `../kit/movimento/gestos.py`.

Troque só o que está entre colchetes. O texto em inglês é o que funcionou; não resuma. Personagem original, sem citar obra, ator, estúdio nem artista
(inegociável 1). Cada imagem gasta a cota do plano dele: peça só o gesto que a cena usa e guarde a folha para reaproveitar.

## Antes de pedir

Escreva o gesto em português, em uma linha por pose, com o que **o corpo todo** faz: a mão que age, a outra mão, ombro, cabeça, coluna, olhar, boca.

| | Mão que age | Outra mão | Ombro e coluna | Cabeça e olhar |
|---|---|---|---|---|
| Pose 1 (de onde sai) | | | | |
| Pose 2 (recuo ou meio) | | | | |
| Pose 3 (a que se segura) | | | | |

Se a pessoa fala nessa hora, peça a boca **fechada e relaxada, com lábios e queixo à vista**: a boca nova (8.32) entra por cima.

## Pedido 1: as três poses-chave

Anexe: imagem 1 = o traço da casa; imagem 2 = o personagem e os rostos dele. Formato deitado (foi usado 1792x1008).

```
Full-color 2D animated film artwork. Image 1 is ONLY the drawing style reference: copy its [outline, shading, hair and light, in a few words]. Do NOT include the people or the place from image 1. Original character, not based on any film, actor or existing artwork. Image 2 shows the character and the faces: draw exactly the SAME [person], same face, same [hair], same [clothes].
ANIMATION KEY DRAWINGS SHEET, landscape, on a perfectly flat plain #00FF00 green background, no shadow on the background, no green on the character: the same [person] drawn THREE times side by side, from left to right, as three consecutive key drawings of ONE single continuous gesture, made by a master 2D animator. In all three drawings: same camera, [front view / body turned a little to the left], same head size, feet of the drawing on the same line, the figure is cut off by the bottom edge of the picture at the hips. Each figure is COMPLETE and joined: head, neck, shoulders, both arms and hands drawn together as one person, never separate parts. Correct, natural anatomy: clear shoulder, upper arm, bent elbow, forearm, wrist and five fingers; the shoulder rises when the arm rises, the elbow leads and the hand follows, the spine and the head take part in the gesture; the two arms never mirror each other; clear readable silhouette. Large figures that fill the height, with a green gap between them, nothing touching. Light from the upper left.
THE GESTURE: [one sentence: who does what, and with what feeling]. DRAWING 1: [...]. DRAWING 2: [...]. DRAWING 3: [...].
No text, no letters, no numbers, no arrows, no frames, no logo, no emblem, no watermark.
```

## Pedido 2: os três desenhos do meio

Anexe só a folha do pedido 1.

```
Full-color 2D animated film artwork. Image 1 is a sheet with three key drawings (left = KEY 1, middle = KEY 2, right = KEY 3) of one gesture of one original character. You are the inbetweener of the same animation studio: draw the MISSING drawings of the SAME gesture, so that all of them play as one smooth movement. Copy exactly the same person, face, hair, clothes, line thickness, colors, light, head size and body size, the same camera and the same place of the hips.
NEW SHEET, landscape, on a perfectly flat plain #00FF00 green background, no shadow on the background, no green on the character: THREE drawings side by side, from left to right, figure cut off by the bottom edge at the hips, complete figures (head, neck, shoulders, both arms and hands together), a green gap between them, nothing touching. Correct natural anatomy, five fingers, the elbow leads and the hand follows.
DRAWING 1 (half way between KEY 1 and KEY 2): [...]. DRAWING 2 (half way between KEY 2 and KEY 3): [...]. DRAWING 3 (just after KEY 3, the arm settles): [...].
No text, no letters, no numbers, no arrows, no frames, no logo, no emblem, no watermark.
```

**Onde pôr os três do meio** depende do gesto:

- **Golpe** (mandar embora, bater na mesa, apontar): um entre 1 e 2, um entre 2 e 3, um logo depois da 3, com o braço assentando.
- **Subida longa** (mão ao cabelo): um antes da 1, com o braço ainda caído, um entre 1 e 2, um entre 2 e 3.
- **Chegada delicada** (tocar o rosto, mostrar um papel): um entre 1 e 2, dois entre 2 e 3 (um terço e dois terços do caminho).

## Exemplo preenchido (o gesto de mandar alguém embora)

- **THE GESTURE:** a proud person refuses to listen and waves somebody away.
- **DRAWING 1:** arms crossed over the chest, chin up, irritated look sideways to the RIGHT, lips pressed.
- **DRAWING 2:** wind-up: one forearm is pulled back across the chest up to the opposite shoulder, the back of the hand near the neck, elbow pointing to the right, torso coiled, angry closed eyes; the other arm still folded across the belly.
- **DRAWING 3:** the same arm has been flung out to the RIGHT at chest height, elbow slightly bent, back of the loose hand outward with relaxed fingers, the shoulder follows, the head is turned away to the LEFT with eyes closed and chin up; the other arm still folded across the belly.
- **Do meio:** 1) the arms are uncrossing, the forearm on top starts to rise, hand still soft, elbow leading; 2) the arm is swinging out fast, elbow straightening, hand still trailing behind and bent back at the wrist, the torso opening; 3) the arm a little lower, elbow bent, wrist flicked UP with the palm outward, like the end of a dismissive wave.

E o `gesto.json` dele (desenhos 0, 1 e 2 = pedido 1; 3, 4 e 5 = pedido 2):

```json
{"folhas":["manda.png","manda_b.png"],
 "roteiro":[[0,0],[0.4,3],[0.5,1],[0.7,4,0,1],[0.77,2,1.6,1],[1.1,5,0.8]], "dura":2.2}
```

## Olhar a folha antes de montar

`python3 ../kit/movimento/gestos.py ver manda.png manda_b.png ver.jpg` mostra os seis desenhos alinhados pelo quadril e a silhueta de cada um. Refaça o pedido se:

- alguma mão tem dedos a mais, colados ou em garra;
- o rosto, a roupa ou o tamanho da cabeça mudou de um desenho para outro;
- os dois braços fazem a mesma coisa;
- a silhueta da pose 3 não deixa entender o gesto;
- duas figuras se encostam (o recorte junta as duas em uma).
