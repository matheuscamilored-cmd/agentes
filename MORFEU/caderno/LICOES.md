# Caderno de lições do MORFEU

Este caderno é a memória do ofício. **Leia antes de montar qualquer prompt** (passo 0 do ciclo).
Depois de cada conferência (`morfeu.py conferir` + olhar a folha de contato + nota de 30), grave **uma lição**
com `morfeu.py licao`. Lição é regra de causa e efeito que vale para a próxima vez, não descrição do clipe.
Ruim: "o pé saiu errado". Boa: "dança em 9:16 sem 'feet visible throughout' -> o modelo corta os pés; escrever sempre".

Formato (o script grava assim, a mais nova embaixo):

```
- AAAA-MM-DD · modelo · receita · nota N/30
  LIÇÃO: causa -> efeito; o que fazer
  PROVA: arquivo, link ou folha de contato
```

Não apague lição de base. Se a prática contrariar uma, grave outra que a substitui e diga qual.

Estado em 21/12/2026: **não calibrado**. As lições de base abaixo vêm do estudo, não de clipe nosso; a primeira
rodada real (com crédito liberado pelo Matheus) grava as primeiras lições da casa.

## Lições de base (do estudo; crédito no fim)

- 2026-12-21 · todos · todas · nota 0/30 (base)
  LIÇÃO: ordem do prompt pesa -> sujeito, ação, câmera, estilo, restrições; o que vem antes ganha quando o texto se contradiz.
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · byte-plus-seedance-2 · blocos · nota 0/30 (base)
  LIÇÃO: blocos com tempo [00:00-00:05] viram cortes de verdade e reancoram rosto, roupa e cor -> clipe de 15 s são 3 tomadas, não 7.
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · todos · estilo · nota 0/30 (base)
  LIÇÃO: uma referência de estilo só -> três diretores ou três filmes no mesmo prompt se anulam; escolha um.
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · veo3-1 · fala · nota 0/30 (base)
  LIÇÃO: boca sincroniza melhor com contenção -> diga o jeito antes da fala ("whispers, holding back tears"), 4 a 10 palavras, câmera parada.
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · todos · som · nota 0/30 (base)
  LIÇÃO: som sem fonte vira barulho genérico -> nomeie a fonte ("fat crackle, one tong clink" e não "sizzle"); com som ligado, direção de som é obrigatória.
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · todos · mãos · nota 0/30 (base)
  LIÇÃO: mão solta em close derrete -> mão apoiada (volante, xícara, mesa), em plano médio; ação contada ("pisa com o pé esquerdo, pula uma vez") estica menos o corpo.
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · todos · referências · nota 0/30 (base)
  LIÇÃO: referência sem função vira mural de inspiração -> dê o trabalho de cada uma ("[Image1] = rosto; [Image2] = roupa").
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · todos · todas · nota 0/30 (base)
  LIÇÃO: clipe ruim quase sempre tem pedido demais -> tire um pedido antes de pôr três.
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · todos · negativos · nota 0/30 (base)
  LIÇÃO: "não" puxa o que nega -> escreva o certo ("hands resting in lap" e não "no bad hands"; "single continuous take" e não "no cuts"), e deixe só uma cauda curta de "No ...".
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · todos · camera · nota 0/30 (base)
  LIÇÃO: dois movimentos que brigam (crash zoom + pan lento) -> o modelo faz um pela metade; um movimento por tomada, ou fases com o segundo escrito.
  PROVA: estudo (higgsfield-ai-prompt-skill, MIT)
- 2026-12-21 · todos · camera · nota 0/30 (base)
  LIÇÃO: "zoom" em movimento físico -> sai zoom de lente (achata); para andar, escreva dolly e a distância ("moves only 10-15 cm over 7 seconds").
  PROVA: estudo (higgsfield-ai-prompt-skill, MIT)
- 2026-12-21 · todos · texto · nota 0/30 (base)
  LIÇÃO: letra gerada pelo vídeo vira sopa de símbolos -> nada de texto na tomada; letreiro, preço e legenda entram depois (MÉLIÈS ou montagem).
  PROVA: estudo (ai-video-skill, MIT)
- 2026-12-21 · todos · imagem2video · nota 0/30 (base)
  LIÇÃO: foto inicial ruim vira vídeo ruim -> faça 2 ou 3 fotos baratas (10 créditos cada) e escolha antes de pagar o vídeo.
  PROVA: estudo (ai-video-skill, MIT)

Crédito: as lições de base foram estudadas em 0xadvait/ai-video-skill (MIT, LESSONS.md e reference/failure-modes.md) e em
OSideMedia/higgsfield-ai-prompt-skill (MIT, skill higgsfield-camera), lidos em quarentena em 21/12/2026, e reescritas na casa.

## Lições da casa (gravadas pela conferência; a mais nova embaixo)

As cinco abaixo são de 15/12/2026, antes de o MORFEU nascer: vídeo realista de um passo de receita (cozinhar frango, só
mãos, 9:16, 37 s) para a Marmiteca. Ninguém deu nota de 30 àqueles clipes, então entram **sem nota** e foram gravadas à mão
em 30/12/2026 (o script exige nota). Não contam como calibragem.

- 2026-12-15 · kling-3-pro (pela ElevenLabs) · imagem2video · sem nota
  LIÇÃO: "slicing/cutting chicken with knife" -> o filtro recusa; "uses a kitchen knife to divide it into three portions" passou. Descreva o resultado do corte, não o ato de cortar.
  PROVA: projeto Marmiteca, frango cozido v1
- 2026-12-15 · kling-3-pro (pela ElevenLabs) · imagem2video · sem nota
  LIÇÃO: cenário igual entre tomadas -> uma foto de referência do lugar, depois um quadro inicial por cena feito a partir dela, e só então imagem para vídeo; sem isso a cozinha muda a cada clipe.
  PROVA: projeto Marmiteca, frango cozido v1
- 2026-12-15 · kling-3-pro (pela ElevenLabs) · mãos · sem nota
  LIÇÃO: tomada pedida só com mãos -> às vezes aparece uma cabeça na borda; confira a folha de contato até o último quadro e recorte ou pule o trecho.
  PROVA: projeto Marmiteca, frango cozido v1
- 2026-12-15 · kling-3-pro (pela ElevenLabs) · imagem2video · sem nota
  LIÇÃO: mudança de estado pequena ("desliga o fogo") -> a mão gira o botão e a chama continua; corrija na montagem ou corte antes, não gaste outra geração.
  PROVA: projeto Marmiteca, frango cozido v1
- 2026-12-15 · kling-3-pro (pela ElevenLabs) · custo · sem nota
  LIÇÃO: conta feita antes evita susto -> 1080p custou cerca de 3.054 créditos por 6 s e 3.563 por 7 s, e a foto 409 (dezembro de 2026; peça a estimativa no dia).
  PROVA: projeto Marmiteca, frango cozido v1
