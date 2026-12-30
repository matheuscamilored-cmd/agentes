# Rodadas 5, 6 e 7 · Digital Owl, do 3D à foto (30/12/2026) · ZÊUXIS v1.1

O exemplo a seguir. A mesma página (landing da Digital Owl) feita três vezes, com a palavra do Matheus em cada volta.

| Rodada | A cena | O que ele disse | O que ficou |
| :-- | :-- | :-- | :-- |
| r5 | Loja em 3D feita em código (Three.js) | "Melhorou bastante, mas evita esse 3D... 99% dos casos você vai usar imagens geradas hiperrealistas... Esse 3D é bem feio." | Cena é foto; 3D em código só se ele pedir |
| r6 | Sete fotos geradas no GPT dele, com a corujinha da marca pousada nelas | "Ficou muito melhor as imagens... essas corujinhas em cima do negócio, nada a ver aí... não tá um negócio puta que pariu... Dá pra melhorar mais." | Mascote só com papel na cena; um contraste grande por foto |
| r7 | Onze fotos, nenhuma coruja: a cidade apagada e uma loja acesa; a câmera desce por dentro da foto até a porta | "Deixa esses efeitos de zoom um pouco mais suaves, porque rodar muito para baixo para poder funcionar fica esquisito." | A cena começa com um giro da roda e toca sozinha em 3,4 s; menos de uma tela de rolagem |

Os arquivos completos (página, fotos no tamanho cheio e os 5 slides) ficam na pasta do projeto, em
`agentes/zeuxis-design-templates/rodadas/`. Aqui vão só as telas, em `telas/`: `tira-da-camera.jpg` (a descida, um
quadro a cada 0,45 s), quatro do computador e `celular.jpg`.

## A história, contada pela imagem

1. A cidade inteira dorme, uma loja está acesa: "A cidade dorme. A sua loja, não."
2. A câmera desce até a porta: a dona entrega a sacola a um cliente.
3. Uma mulher diante da porta fechada, no escuro, com o celular: o que acontece sem site.
4. A dona sai da tela do celular com o pão na mão: o que acontece com site.
5. A mesma cidade antes do amanhecer, com as outras lojas acendendo uma por uma: o convite.

## Como as fotos foram feitas

No GPT do Matheus, sem custo extra, uma por vez, em inglês e na mesma conversa (é o que mantém a loja, a dona e a rua
iguais). A receita está na seção 8.3 do prompt. Os modelos de frase:

- **De longe:** "Ultra-realistic night photograph from above, full-frame camera, 35mm lens. A whole old town asleep in light
  rain: dark roofs, fog, empty wet streets, every window dark. Only ONE small shop is lit, centred at about 71% of the
  width; warm light spills on the wet cobblestones. The left 45% stays dark and quiet. No text, no letters, no logos, no
  animals, no cars, not an illustration, not a 3D render, no miniature look."
- **A do meio:** "Same shop, same street, same night. The camera is now exactly halfway between the last photo and the door..."
- **De perto:** "Same shop, seen from the wet street, camera at knee height. The owner, in a mustard apron, hands a paper
  bag to a customer with both hands; they look at each other, not at the camera..."
- **A mesma cidade, outra hora:** "Exactly the same camera position, same framing, same buildings as the first photo. Only this
  changes: it is just before dawn, about fifteen other shops now have their lights on, and a few people walk in the street."

## Como a câmera foi feita (receita 16 de `ANIMACOES.md`)

- `profundidade.py mapa` em cada foto (4 a 9 KB por mapa) e `encaixe` no par noite e amanhecer: 0,9 px.
- `camera.js` com três fotos num voo só. A segunda começa no tamanho em que a primeira termina, e o cliente fica no
  mesmo ponto da tela na troca da segunda para a terceira: sem isso aparece um "fantasma" dele.
- O relógio dá o ritmo, não a roda: a primeira versão andava colada na rolagem por três telas e meia, e ele estranhou. A
  segunda soltou só a câmera; a loja que se monta no celular ainda deslizava atrás da rolagem, e ele achou "bugado". Na
  terceira, toda cena toca inteira sozinha: a abertura em 3 s a partir do primeiro movimento, a loja em 3,4 s, a dona em
  2,6 s, os celulares em 1,6 s e a cidade acesa em 3 s.
- Com a cena tocando até o fim, apareceu um rasgo na borda do saco de pão: `avanca` baixou de 0,16 para 0,11 (0,14 no celular).

## Conferido

`conferir_template.py --final` 100 e `provar_template.mjs` 100 em 390 e 1440 px; olhada em 360, 390, 820, 844, 1440 e
1920 px e com reduzir movimento, sem erro e sem rolagem de lado. Não testada num celular simples de verdade.

## O que as rodadas mudaram nos scripts

- `provar_template.mjs`: P5 mede o texto em cima da foto nos pixels; P11 aceita frase que só aparece no meio da cena e
  cena que toca sozinha (para onde ela está e espera até 6 s); P12 cobra imagem na primeira tela.
- `conferir_template.py`: T25 (rótulo pequeno, 01/02/03) e T26 (página sem imagem com profundidade).
- Novos: `lado_a_lado.mjs` e `profundidade.py`.
