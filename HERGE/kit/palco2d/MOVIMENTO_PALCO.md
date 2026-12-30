# Braços, passo e corrida no palco 2D (30/12/2026)

Complementa `../movimento/GUIA_MOVIMENTO.md`. Aqui o personagem é quase sempre de frente, então valem estas receitas.

- **Andar e correr:** `G(c,P,x,y+pisa(ph,10),s,l,...,**anda(ph,am))`. `anda` devolve pernas e os dois braços: braço ao contrário da perna, cotovelo só para a frente, perna e braço de longe desenhados atrás.
  - `am` positivo anda para a direita, negativo para a esquerda. `anda(ph,150,1)` corre. `frente=1` vem ou vai na direção da câmera.
  - Mão ocupada: `anda(ph,am,so='be')` cuida só do braço livre; passar o `bd=` à parte.
  - Pé sem patinar: `ph=(distância andada)/(2*am*s)*math.pi`. Terminar com `am` indo a zero.
  - `pisa` abaixa o corpo quando os dois pés tocam o chão. Só na corrida o corpo sobe com as pernas abertas.
  - Passo normal 12 quadros, corrida 8. Cenário corre na mesma velocidade do pé.
- **Celular, copo ou pano na frente do corpo:** `bd=dict(b=(66,240),L=(215,170),pose='segura',ang=-16)`. Cotovelo embaixo, mão no peito, acima da legenda.
- **Braço parado:** mão em (±190,494). Com (±185,470) o cotovelo abre e parece mão na cintura.
- **Braço para cima:** `b=(±205,-305),atras=True`, e em grupo só o braço de fora, senão passa na frente do rosto do vizinho.
- **Braço que entra na tela vindo de fora:** `reto=True` com L grande; sem isso o cotovelo dobra de repente no caminho.
- **Gesto que muda de lugar:** escrever `dobra=` fixo e levar a mão por um caminho que não passe em cima do ombro; sem isso o cotovelo troca de lado num quadro.
- **Entregar ou pegar:** cotovelo embaixo dos dois lados (dobra=1 para quem está à esquerda, -1 para quem está à direita).
- **Conferir:** `python3 fiscal.py epNN` (segundos) aponta punho torcido, cotovelo alto, osso esticado, pulo e cenas com caminhada. Depois olhar quadros SEGUIDOS dessas cenas. Em corrida, "pulo" é normal.
- `idx.py epNN s05 s09` dá os números das cenas para o render.py.
- **Final:** todo vídeo termina pedindo para seguir a página, inclusive história fechada (cena `sseg`).
- **Manga que pisca:** com o braço quase reto a manga sumia por 1 ou 2 quadros (falha da união de formas do Skia). Corrigido em `braco` de gente.py. `fura_manga.py epNN` procura isso no vídeo inteiro em segundos.
- `tira.sh epNN saida.png "12.5:8"` mostra 12 quadros seguidos do vídeo pronto (segundo 12,5, 8 por segundo).
- Dentro de `while read`, chamar ffmpeg sempre com `</dev/null`, senão ele engole a lista.
