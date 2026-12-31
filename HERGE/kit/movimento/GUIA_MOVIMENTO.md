# Guia de movimento dos personagens 2D (30/12/2026)

Pedido do Teus: "a caminhada do vídeo da gordura, ele está caminhando igual ao curupira... pesquisa técnicas básicas e
avançadas de animação e implementa isso nos agentes que estão gerando os vídeos". Vale para TODO vídeo com personagem.

**Braço, gesto e emoção no corpo (31/12/2026):** ler `GUIA_CORPO_E_BRACOS.md` e usar `gestos.py`. Este guia aqui é o da caminhada, do pulo e da corrida.

## O que usar
- `movimento.py`: só usa `math`, serve em qualquer motor (Skia, SVG, Canvas). Devolve as juntas em pixels, com o chão em y=0.
- `conferir_movimento.py`: fiscal. Rode depois de mexer em qualquer passo; ele reprova joelho ou cotovelo ao contrário, osso
  que estica, pé que patina ou fura o chão, braço junto com a perna do mesmo lado e tranco.
- `exemplo_fiscal_bracos.py`: fiscal de vídeo pronto. Espia todas as chamadas de `braco()` quadro a quadro e aponta punho
  torcido (mais de 78°), cotovelo levantado com a mão embaixo, osso esticado e mão que pula. Achou 6 defeitos em 7 vídeos.
- `anda_antes.jpg` / `anda_novo.jpg` / `folha_poses.jpg`: o errado, o certo e as poses (levantar, agachar, pular, correr).

```python
import movimento as mv
f = t/mv.ciclo('normal') + .1          # fase em ciclos (1 ciclo = 2 passos)
R = mv.passada(f,'normal')             # R['perto'] e R['longe']: quadril, joelho, tornozelo, pe, dedo, ombro, cotovelo, punho, mao
chao_x = mv.avanco(f,'normal')*escala  # o cenário TEM que andar isto; é o que tira a patinada
```
Jeitos: normal, passeio, apressado, cansado, alegre, sorrateiro, idoso, corrida.
Outras poses: `parado(t)`, `freia(f0,u)` + `freia_dist`, `arranca(u,f)`, `agacha(u)`, `senta(u,assento)` (levantar = 1-u), `pula(t)`.
Soltos (cabelo, rabo, capa, mochila): `Mola`, `atraso()`. Gesto: `gesto()` (antecipa, passa do ponto, assenta), `arco()`.
Ordem de desenho de perfil: braço de longe, perna de longe, perna de perto, tronco, cabeça, braço de perto. O que é de longe fica mais escuro.
Som do passo: quando `f` passa por 0 e por 0,5 (calcanhar no chão).

## Por que parecia o curupira
1. Cotovelo dobrava para a frente e a mão ia para trás (lado errado na conta da junta).
2. Braço 90° fora do tempo da perna. O certo é o OPOSTO da perna do mesmo lado.
3. Quadril baixo demais: os dois joelhos sempre dobrados.
4. Pé duro, sem calcanhar nem ponta.
5. Parou congelado no meio do passo.

## Básico: o ciclo de andar
| Pose | O que acontece |
|---|---|
| Contato | calcanhar da frente toca, perna quase reta, braços na abertura máxima, oposta à das pernas |
| Baixo | o peso cai, joelho da frente dobra 10 a 15°, corpo no ponto mais baixo |
| Passagem | perna de apoio quase reta, a outra passa com joelho a uns 60° |
| Alto | sobe na ponta do pé de trás, corpo no ponto mais alto |

- Tempo a 24 quadros por segundo: passo normal 12 quadros, passeio 16, cansado 20, apressado 8 a 10, corrida 8.
- Pé: calcanhar, chapado, ponta. O dedo é o último a sair. Pé no chão não desliza.
- Joelho só dobra para trás; cotovelo só dobra para a frente. O braço nunca passa de uns 25° para trás no passo normal.
- Mão e antebraço chegam um pouco depois do braço. Cabeça estável, tronco 2 a 4° para a frente.
- Corrida: um instante com os dois pés no ar, corpo inclinado inteiro, cotovelo a uns 90°, pé cai embaixo do corpo.

## Básico: 12 princípios, em uma linha cada
Amassar e esticar (volume igual) · antecipação (recuo antes da ação) · encenação (uma ideia por vez, silhueta clara) · pose a
pose · o que é solto continua depois que o corpo para · acelera e freia (nada começa nem para de repente) · arcos (mão, cabeça
e quadril andam em curva) · ação secundária · tempo (mais quadros = mais pesado) · exagero · desenho sólido · carisma.

## Avançado
- **Quadril manda**: em sentar, levantar, pular e empurrar, o quadril começa, a coluna segue, a cabeça assenta por último.
- **Equilíbrio**: parado, o peso fica entre os pés. Para levantar da cadeira o tronco vai à frente ANTES de o quadril subir.
- **Sentar**: 18 a 28 quadros (antecipa 6 a 10, desce 8 a 12, assenta 4 a 6). Agachar: quadril para trás e para baixo.
- **Pulo**: agacha, estica até a ponta do pé, voa em parábola, cai amassando, assenta.
- **Quebra das juntas em sequência**: ombro, cotovelo, punho, dedos, cada um uns 2 quadros depois do anterior.
- **Gesto com braço: interpolar os ÂNGULOS das juntas**, não a posição da mão. Mão em linha reta faz o cotovelo pular de lado.
- **Mola** para tudo que é solto: rigidez + amortecimento, no lugar de seno puro.
- **Parado nunca é congelado**: respiração, piscada, peso trocando de perna.
- **Misturar duas poses** se faz nos ângulos (`mistura`), nunca nos pontos: nos pontos o osso encolhe.

## Rosto e mãos (achados em 30/12)
- **Olho fechado é uma linha curva** com a pálpebra lisa, nunca um círculo vazio com contorno (parece sem olho). Sorrindo de
  olho fechado, o arco é para cima. Piscada: 4 a 5 quadros, a cada 3 s mais ou menos, e nunca em todos ao mesmo tempo.
- Pulo visto de 3/4: `pula(t, bracos=(-125,125))` abre os braços em Y; os dois para a frente tapam o rosto.
- Mão que segura algo (prancheta, celular, halter): o punho segue o antebraço e o objeto segue a mão, nunca o contrário.
- Gesto que entra junto com a troca de cena começa ANTES da troca, senão o braço atravessa a tela em 2 quadros.

## Antes de entregar (obrigatório)
1. `python3 conferir_movimento.py` sem reprovação.
2. Fiscal de braços no vídeo inteiro.
3. Olhar 24 quadros SEGUIDOS de cada cena em que alguém anda, corre, senta, levanta ou pega algo. Folha de 1 quadro por
   segundo não mostra defeito de movimento: foi assim que o curupira passou.
   `ffmpeg -ss 0.5 -i video.mp4 -t 1 -vf "fps=24,scale=230:-1,tile=8x3" -frames:v 1 passo.jpg`
4. O pé aparece? Legenda em cima do pé esconde a caminhada; suba a câmera.
5. Perguntas: mão no fim do braço, sem torção? cotovelo e joelho para o lado certo? algum pé patina? alguém congelou no meio?

## Fontes
Poses e tempos: cursa.app (walk, run, body mechanics), Monmouth University, SIGGRAPH "Learning to walk", SBCC. Ângulos:
Wikipedia "Lower-limb walking pattern", University of Missouri "Normal Gait". Braços: PMC6935151 e PMC2817299. Princípios:
Wikipedia "Twelve basic principles of animation". Centro de gravidade: awn.com. Molas: gamedeveloper.com. Lido em 30/12/2026.
