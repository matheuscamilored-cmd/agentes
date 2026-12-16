# Rodada 5 · teste A/B de ganchos (15/12/2026)

**Pergunta da rodada:** com o mesmo episódio (Camada por Camada #1, rodada 3), qual primeira fala segura mais gente
nos 3 primeiros segundos? O resto do roteiro, a bíblia, a trilha e as cenas ficaram iguais; só a 1ª fala e o
plano 1 acompanham a fala (a palavra "fatia" dispara o corte do foguete em qualquer variante).

Arquivos: `A/`, `B/`, `D/` (roteiro, falas, visemas, episódio), `C/roteiro.txt` (cortado no texto),
`montar.py` e `biblia.json` (os do R3; para filmar uma variante, copie os dois para a pasta dela),
`ganchos_r5.jpg` (quadros de 0,2 a 4,0 s). Prévias de 5 s em
`/mnt/project-files/agentes/herge-videos-flat/rodada-5/gancho_A.mp4`, `gancho_B.mp4`, `gancho_D.mp4`.

## As quatro aberturas

| | 1ª fala | palavras | "você" | fim da 1ª fala | conferir.py | laço lido em voz alta ("Tudo porque alguém pensou: ...") |
|---|---|---|---|---|---|---|
| A | Se você fatiar um brinquedo em mil camadas, dá pra imprimir ele. | 12 | 0,28 s | 3,72 s | 0 avisos | perfeito (é a frase do pensamento) |
| B | Esse foguete foi fatiado em mil camadas. De propósito. | 9 | não tem | 3,57 s | 1 aviso (sem "você") | fraco: afirmação não é pensamento |
| C | Você sabia que dá pra imprimir um brinquedo fatiado? | 9 | 0,0 s | (não filmada) | 1 aviso (fórmula batida) | ok |
| D | Você consegue fatiar um foguete em mil camadas? | 8 | 0,15 s | 2,80 s | 0 avisos | bom (pergunta que alguém se fez) |

C caiu no texto: "Você sabia" é a abertura mais gasta dos explicadores e o conferidor avisa antes de gastar render.

## O que os quadros mostram

- **D chega ao miolo 0,9 s antes de A.** Aos 4,0 s, D já está no bico de impressão (2ª cena); A ainda está em
  "Parece mágica, mas". Num formato em que a queda maior é nos 3 primeiros segundos, quase um segundo a menos de
  promessa é muito.
- **A explica mais.** "dá pra imprimir ele" entrega a promessa inteira na 1ª fala; D deixa a resposta para a 2ª.
  Para quem nunca viu impressão 3D, A é mais claro; para o público que já segue o canal, D é mais rápido.
- **B tem tempo morto.** De 2,4 a 3,2 s só a legenda muda ("De propósito."): a pilha de mil camadas já estava
  pronta. O conferidor passou (o vão máximo ficou abaixo de 2,5 s), mas o olho sente. A piada do "de propósito"
  precisa de uma imagem própria (uma piscada do Fio, um carimbo) ou sai.
- **Erro achado nesta rodada (vale para o R3):** o punho "saía" para baixo até y = +700 e estacionava cortado na
  borda de baixo, na faixa dos botões da plataforma, por 1,8 s (2,1 a 3,9 s). O conferidor não via porque o resto
  da tela mexia. Correção: saída até y = +1400 em 0,45 s; R3 refilmado
  (`rodada-3/r3_camada_por_camada_ep1_v2.mp4`). O `conferir.py` 1.1 ganhou a conferência
  "nada cortado e parado na borda de baixo" (pega o R3 v1 em 2,1 s; não confunde com o tubo do intestino do R4
  nem com o busto dos closes do R2).

## Nota do gancho (0 a 5)

| | parar o dedo (1º quadro) | promessa clara | velocidade | "você" | laço | total |
|---|---|---|---|---|---|---|
| A | 4 | 5 | 3 | 5 | 5 | 22 |
| B | 4 | 3 | 3 | 1 | 2 | 13 |
| D | 4 | 4 | 5 | 5 | 4 | 22 |

Empate técnico entre A e D na mesa: quem decide é o público.

## Decisão: A e D vão para o teste de verdade

1. Publicar o episódio inteiro duas vezes no Instagram como **Reels de teste** (vão para quem não segue a conta),
   no mesmo horário em dias seguidos, mesma capa e mesma legenda. Só a abertura muda.
2. Ler depois de 72 horas, nos dados do Reel: **retenção nos 3 primeiros segundos** (ou a taxa de pulo, quando
   a conta mostrar) e **% médio assistido**. Ganha a de maior retenção nos 3 s se a diferença passar de 5 pontos;
   abaixo disso, fica a mais curta (D), porque o resto do vídeo é igual.
3. A vencedora vira a abertura padrão da série ("Você consegue...?" ou "Se você..."); a perdedora entra no banco
   de ganchos com o número medido. Três testes assim já dizem qual fórmula este público prefere.

## Lições para o processo (entram no HERGÉ v1.0)

1. **Gancho se testa em par, nunca sozinho**: mesmo corpo, só a 1ª fala muda; 3 a 4 versões no texto, o
   conferidor corta as fracas, 2 viram vídeo.
2. **Ler o laço em voz alta com cada gancho**: a última fala + a 1ª fala têm que soar como uma frase só. A
   conferência automática do laço só olha a pontuação; esta parte é ouvido.
3. **Mais curta ganha no empate**: cada 0,3 s a menos até a promessa conta.
4. **Piada de texto precisa de imagem**: fala sem mudança na tela por quase 1 s é tempo morto, mesmo que o
   conferidor passe.
5. **Saída tem que sair**: peça que deixa a cena vai inteira para fora do quadro (y além de ±1400 no 9:16) ou some
   com efeito; nunca estaciona na borda de baixo.
