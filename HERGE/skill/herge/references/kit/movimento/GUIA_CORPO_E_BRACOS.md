# Guia de corpo e braços (31/12/2026)

Pedido do Matheus (31/12/2026): *"a movimentação dos braços (...) tá bizarramente feia (...) faz uma pesquisa ampla sobre movimentação de corpo"*;
*"faz um estudo bem amplo a respeito, sobre animação de corpo (...) E o que você aprender, você coloca nos agentes"*.
**APROVADO por ele no mesmo dia**, vendo dois gestos refeitos por este método: *"Os braços ficaram perfeitos (...) Ficou maravilhoso. Vamos usar isso
aqui pra frente em todas as animações. Movimentação perfeita."* É o PADRÃO de todo gesto em todo vídeo (HERGÉ 8.34).
O passo (andar, correr, sentar, pular) está em `GUIA_MOVIMENTO.md`. O que ele viu foram gestos da cintura para cima: corpo inteiro com
as pernas mudando de lugar ainda não foi provado por este método.

## Por que os braços ficaram feios
Cada braço era uma peça recortada inteira (ombro ao dedo) girando num pino no ombro. Resultado: cotovelo que não dobra, manga dupla, mão em garra que
não muda, os dois braços espelhados, corpo parado enquanto o braço roda. A conferência automática passou, porque mede ritmo, luz e som, não anatomia.
**REGRA 1: braço nunca é uma peça única girando no ombro.** Ou o personagem inteiro é desenhado pose a pose (este guia), ou o braço tem pelo menos
braço + antebraço + mão com ângulos próprios (`movimento.py`).

## O método que funcionou: pose a pose, corpo inteiro
1. **Escrever o gesto em 3 poses-chave** (começo, meio, fim) e o que o corpo faz junto: ombro, cabeça, coluna, a outra mão.
2. **Folha 1, poses-chave**: pedir ao GPT, numa imagem só, o MESMO personagem 3 vezes lado a lado, inteiro até o quadril, fundo verde liso, mesma câmera e
   mesmo tamanho. Uma imagem só é o que segura a cara, a roupa e o tamanho iguais. Pedido pronto: `../../modelos/gesto_pose_a_pose.md`.
3. **Folha 2, desenhos do meio**: mandar a folha 1 como referência e dizer "you are the inbetweener": 3 desenhos entre as poses. Pedido pronto no mesmo arquivo.
   Total: 6 desenhos por gesto, 2 imagens, ~2 min no GPT. Cada folha gastou de 3 a 4% da cota de 5 horas do plano: guarde e reaproveite as prontas.
4. **Ampliar 2x** (RealESRGAN anime, ~3 min por folha na nuvem) se a figura passar de 900 px de altura na tela.
5. **Montar com `gestos.py`**: primeiro `python3 gestos.py ver folha.png folha_b.png ver.jpg`, para ver os 6 desenhos alinhados e a silhueta de cada um. Ele recorta o verde, separa as 3 figuras, alinha todas pelo quadril (o quadril não pula) e troca os desenhos no tempo certo.
   Trocar o desenho de verdade, sem dissolver um no outro (dissolver faz fantasma de 2 braços).
6. **Olhar 18 a 24 quadros seguidos de cada gesto** antes de gravar: `python3 gestos.py tira gesto.json tira.jpg --de 14.2`.

```python
from gestos import figura
#                                  (a partir de t, desenho, força da chegada em graus, 1 = rastro de 1 quadro só no golpe rápido)
figura(c, ('gesto.png','gesto_b.png'), [(27.3,3),(27.80,0),(27.93,4),(28.00,1),(28.13,5),(28.27,2,-1.3)], x=600, chao=1990, alt=1400, t=t)
# desenhos 0,1,2 = poses-chave da 1a folha; 3,4,5 = desenhos do meio da 2a
```
Fora de uma cena, o mesmo roteiro vai num `gesto.json` (formato no topo do `gestos.py`), e o script avisa quando o tempo foge da tabela abaixo.

## O tempo do gesto (30 quadros por segundo)
| Parte | Quanto dura |
|---|---|
| Parado antes | 0,4 s ou mais; a pessoa precisa ver a pose de onde ele sai |
| Antecipação (recuo para o lado contrário) | 0,15 a 0,25 s; gesto forte pede recuo maior |
| Desenhos do meio | 2 a 4 quadros cada; no trecho mais rápido, 2 |
| Chegada | passa do ponto 1 a 1,6 grau e volta em ~0,3 s |
| Segurar a pose final | 0,6 s ou mais; com respiração leve, nunca congelada |
- O gesto que ilustra uma palavra chega na pose forte **0,2 a 0,5 s ANTES da palavra**, nunca depois. O golpe da mão cai na sílaba forte.
- Quem fala faz um golpe de mão a cada ~1 s, no máximo. Entre um e outro, a mão descansa.
- Trocar de desenho a cada 2 quadros ("de dois em dois") é o normal do 2D bonito. Mais desenhos perto das poses, menos no meio: acelera e freia.
- Rastro (o desenho de antes, claro e borrado) só no trecho rápido, 1 quadro, 2 no máximo.

## Como o corpo se mexe
- **Começa no quadril e no tronco**, depois ombro, cotovelo, pulso, dedos. Cada junta começa 1 ou 2 quadros depois da anterior; a mão é a última a chegar.
- **O ombro participa**: passou da horizontal, o ombro sobe junto. Braço levantado com ombro baixo é o defeito que mais parece boneco.
- **O cotovelo guia, a mão segue.** Pulso mole no caminho, firme na chegada. Dedos diferentes entre si, nunca garra.
- **Nunca gêmeos**: os dois braços não fazem a mesma coisa nem no mesmo tempo. Uma mão age, a outra segura algo, entra no bolso, agarra a roupa.
- **Tudo em arco.** Mão, cabeça e quadril andam em curva. Linha reta é robô.
- **As partes não param juntas**: para o corpo, depois o braço, depois a mão, depois o cabelo e a roupa.
- **Olho primeiro**: o olhar vai antes, a cabeça segue, o tronco vem por último. Virada de cabeça costuma ter piscada no meio (fecha em 3 a 5 quadros,
  abre em 2 a 4).
- **Peso numa perna só**: quadril inclina para um lado, ombros para o outro. Reto e simétrico é manequim.
- **Linha de ação**: uma curva só da cabeça ao quadril diz a pose. Silhueta preta tem que dar para entender: mão para fora do corpo ou bem destacada.

## Emoção no corpo
| Emoção | Corpo e braços | Tempo |
|---|---|---|
| Orgulho, vaidade | peito aberto, queixo alto, cotovelo para fora | devagar, segura muito |
| Alegria | corpo aberto, braços altos, cabeça para cima | rápido e solto |
| Raiva, desprezo | recuo forte, braço lançado, cabeça vira para o outro lado | recuo e golpe secos |
| Medo, desespero | encolhe: ombros altos, cotovelos colados e bem dobrados, mãos perto do rosto e do peito | sobressalto, depois tremor pequeno |
| Vergonha, insegurança | cotovelo colado, ombro caído, olhar baixo | lento, sem chegada forte |
Medida (PMC7148324, atores filmados): no medo os braços e pernas ficam bem mais dobrados que na alegria (ângulo médio 121 contra 148) e o corpo contrai
mais; o movimento com emoção é ~1,7 a 2 vezes mais rápido que o neutro (velocidade média 3,1 a 3,7 contra 1,9).
**Quatro botões do gesto (Laban)**: peso (forte ou leve), tempo (súbito ou sustentado), espaço (direto ou indireto), fluxo (preso ou livre). Direto = caminho
reto da mão; indireto = cotovelo guia e a mão ondula; livre = passa do ponto; súbito = quase todo o caminho em poucos quadros. Escolher antes de pedir os desenhos.

## Antes de entregar
1. Algum braço gira inteiro sem dobrar o cotovelo? Refazer.
2. Os dois braços estão iguais ou espelhados? Mudar um.
3. O ombro sobe quando a mão passa do peito? A cabeça e a coluna participam?
4. O quadril fica no lugar de um desenho para o outro? O tamanho da cabeça é o mesmo?
5. Dá para ler o gesto sem som e só pela silhueta?
6. O gesto chega antes da palavra?
7. Personagem falando: a boca nova (`../boca/`) entra por cima do desenho da pose.

## O que um vídeo inteiro ensinou (31/12/2026)
O primeiro vídeo inteiro por este método ficou pronto no mesmo dia. **O Matheus aprovou o trecho dos braços; do vídeo inteiro ainda não disse nada.** Valem como lição de quem fez:
- **Fala em cima da pose:** marque a boca (`../boca/`) no desenho em que a pessoa fala, com os pontos em pixels da **folha**, e ponha por cima só dele: `figura(..., sobre=boca_na_pose(folhas, i, B, B(**canais)))`.
  Ela some quando o desenho troca e acompanha o corpo. Confira um quadro a cada 0,1 s da fala.
- **Câmera junto do gesto:** comece perto e abra de 0,1 a 0,4 s **antes** de o braço subir, para a mão nunca sair do quadro.
- **Tamanho:** a folha do GPT veio com 1774 px de largura. Amplie 2x **antes** de marcar a boca e de fazer o que depende dela; ampliada depois, refaz tudo.
- **Marca presa ao corpo** (círculo, seta, brilho): guarde o ponto em fração da altura da figura e calcule de novo quando a câmera muda.
- **Braço que estica** (personagem elástico, caso raro): peça só o desenho esticado e faça os do meio com o braço crescendo pelo próprio caminho, a mão sempre na ponta. Nada gira no ombro. Código por desenho, não está no kit.
- **Ordem:** quadros seguidos de cada gesto, depois o vídeo inteiro, e mais uma tira tirada do arquivo final.

## O que foi visto e ficou de fora
Meta AnimatedDrawings (anima desenho por esqueleto, código aberto, parado desde set/2025): entorta o desenho, o que o Matheus já recusou. FILM e RIFE (criam quadro
entre duas fotos): bons entre desenhos quase iguais; com braço em lugares diferentes, borram. ToonCrafter: precisa de placa forte. DragonBones, Synfig e OpenToonz: bons
para boneco em peças; o desenho continua tendo que ser feito. Boneco em peças: junta em meio círculo sobreposto e sem contorno na emenda (Toon Boom).

## Fontes
Braço e juntas: [Brian Lemay](https://www.brianlemay.com/Pages/animationschool/animation/1stsemesteranimation/successivebreaking.html), [Neff, UC Davis](https://www.cs.ucdavis.edu/~neff/papers/LessonsFromTheArts.pdf),
[Animation Garden](https://theanimationgarden.blogspot.com/2009/06/anatomical-posing-tips.html), [CGChannel](https://www.cgchannel.com/2010/07/tutorial-posing-and-body-language-part-2/), [Animation Mentor, mãos](https://www.animationmentor.com/blog/tutorial-how-to-animate-hand-gestures/),
[Toon Boom](https://docs.toonboom.com/help/harmony-12-2/premium/rigging/fix-articulations.html). Pose: [Animator Island 1](https://www.animatorisland.com/?p=2053) e [2](https://www.animatorisland.com/perfect-posing-2-appealing-and-readable/).
Gesto e fala: [PMC6137092](https://pmc.ncbi.nlm.nih.gov/articles/PMC6137092), [arXiv 2404.14952](https://arxiv.org/html/2404.14952v1). Emoção: [PMC7148324](https://pmc.ncbi.nlm.nih.gov/articles/PMC7148324), [Greater Good, Berkeley](https://greatergood.berkeley.edu/article/item/how_your_body_posture_communicates_feelings_to_others).
Laban: [EMOTE, SIGGRAPH 2000](https://www.cis.upenn.edu/~badler/siggraph00/emote.pdf), [Wikipedia](https://en.wikipedia.org/wiki/Laban_movement_analysis). Olho e piscada: [Animation Mentor](https://www.animationmentor.com/blog/tutorial-animate-blinks-eye-movement/).
Arcos: [Western Kentucky University](https://people.wku.edu/joon.sung/edu/anim/3d/theory/fundamentals.html). 2D econômico e misto: [Animation Obsessive](https://animationobsessive.substack.com/p/dont-call-it-limited-animation), [Motionographer](https://motionographer.com/2023/03/21/7-ways-to-mix-frame-by-frame-and-rigged-animation),
[smear](https://blog.cg-wire.com/smear-frames/), [troca de desenhos](https://svahanim1.blogspot.com/2025/03/the-evolution-of-artwork-swapping-in.html). Ferramentas: [AnimatedDrawings](https://github.com/facebookresearch/animateddrawings), [FILM](https://github.com/google-research/frame-interpolation). Lido em 31/12/2026.
Peso numa perna só e linha de ação são regra comum de desenho; vi os resultados da busca, não abri uma fonte só para elas.
