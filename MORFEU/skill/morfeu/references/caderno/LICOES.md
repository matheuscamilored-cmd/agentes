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
Estado em 2026-12-30 (v1.2): **começou a calibrar**. As lições da casa, no fim, vêm de clipes entregues, ainda sem a nota de 30
(por isso "0/30 (sem nota)"): valem mais que as de base e menos que uma lição com nota.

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
- 2026-10-18 · veo3-1 · corpo · nota 0/30 (base)
  LIÇÃO: o modelo puxa o corpo para o padrão dele -> corpo na primeira linha, antes do rosto, e as proporções repetidas no que se mantém; câmera em 3/4, porque de perfil some.
  PROVA: vídeos de exercício do LifeFit, avaliados pelo Matheus (sem nota de 30)
- 2026-10-18 · todos · laço · nota 0/30 (base)
  LIÇÃO: demonstração com 1 s parado no começo não emenda -> começar na posição inicial, só repetições inteiras e iguais, último quadro igual ao primeiro.
  PROVA: vídeos de exercício do LifeFit, avaliados pelo Matheus (sem nota de 30)
- 2026-10-18 · todos · laço · nota 0/30 (base)
  LIÇÃO: personagem acena, anda ou mexe no cabelo no meio do exercício -> bloco LOOP: a ação única primeiro, depois a lista curta do que fica de fora.
  PROVA: vídeos de exercício do LifeFit, avaliados pelo Matheus (sem nota de 30)
- 2026-10-18 · todos · duração · nota 0/30 (base)
  LIÇÃO: movimento alternado dos dois lados não cabe em 8 s -> um lado só, dito no texto.
  PROVA: vídeos de exercício do LifeFit, avaliados pelo Matheus (sem nota de 30)
- 2026-10-18 · byte-plus-seedance-2 · referências · nota 0/30 (base)
  LIÇÃO: repetir a descrição do corpo com foto de referência briga com a foto -> começar por "The woman from the reference image" e descrever só o movimento.
  PROVA: vídeos de exercício do LifeFit, avaliados pelo Matheus (sem nota de 30)

Crédito: as lições de base foram estudadas em 0xadvait/ai-video-skill (MIT, LESSONS.md e reference/failure-modes.md) e em
OSideMedia/higgsfield-ai-prompt-skill (MIT, skill higgsfield-camera), lidos em quarentena em 21/12/2026, e reescritas na casa.

## Lições da casa (gravadas pela conferência; a mais nova embaixo)

- 2026-12-21 · kling-3-0 · transicao-de-roupa · nota 0/30 (sem nota)
  LIÇÃO: segunda foto feita com a primeira como referência -> quarto e luz iguais nos dois clipes, e o corte some; nunca gerar as duas fotos soltas.
  PROVA: transição de roupa entregue em 21/12/2026 (MORFEU 16.1 A)
- 2026-12-21 · kling-3-0 · coreografia · nota 0/30 (sem nota)
  LIÇÃO: ação contada por segundo no prompt -> movimento certo e mãos boas na primeira geração; escrever o que acontece em cada segundo.
  PROVA: transição de roupa entregue em 21/12/2026 (MORFEU 16.1 A)
- 2026-12-21 · todos · corte · nota 0/30 (sem nota)
  LIÇÃO: palma cobrindo a lente no fim de um clipe e no começo do outro -> emenda invisível; pedir a palma nos dois prompts.
  PROVA: transição de roupa entregue em 21/12/2026 (MORFEU 16.1 A)
- 2026-12-30 · todos · filmagem-real · nota 0/30 (sem nota)
  LIÇÃO: guia desenhada fora da cena -> perspectiva e luz não batem com a filmagem; fazer a guia sobre um quadro real e travar a câmera.
  PROVA: MORFEU 16.1 B
- 2026-12-30 · todos · objeto-parado · nota 0/30 (sem nota)
  LIÇÃO: gerar vídeo para trocar um objeto parado -> caro e treme; editar uma foto e colar por máscara custou 12 créditos.
  PROVA: MORFEU 16.1 C
- 2026-12-30 · todos · custo · nota 0/30 (sem nota)
  LIÇÃO: cotar sem a foto de referência -> o preço real vem maior (12 virou 16); cotar com a referência anexada e deixar folga.
  PROVA: MORFEU 11

- 2026-11-24 · minimax-h3-max · imagem2video · nota 0/30 (sem nota)
  LIÇÃO: vela acesa com a tampa fechada na foto-chave -> a chama fica falsa e o vídeo repete o erro; escrever "lids off, resting beside the jars" ou consertar a foto antes de animar.
  PROVA: anúncio de Natal da MACAJU, 15 s, 24/11/2026 (arquivos no projeto Macaju)
- 2026-11-24 · todos · imagem2video · nota 0/30 (sem nota)
  LIÇÃO: texto, preço e logo feitos em código por cima do clipe -> mudar frase ou formato (9:16 e 4:5) sai de graça; nunca regerar vídeo por causa de letra.
  PROVA: anúncio de Natal da MACAJU, 15 s, 24/11/2026 (arquivos no projeto Macaju)
- 2026-11-24 · minimax-h3-max · imagem2video · nota 0/30 (sem nota)
  LIÇÃO: prompt de vídeo com "no music" e trilha gerada à parte -> a música atravessa os cortes e as 3 cenas parecem um filme só.
  PROVA: anúncio de Natal da MACAJU, 15 s, 24/11/2026 (arquivos no projeto Macaju)
- 2026-11-24 · todos · imagem2video · nota 0/30 (sem nota)
  LIÇÃO: orçar só as cenas que dão certo -> 3 cenas somavam perto de 10 mil créditos e o gasto foi perto de 15 mil; dar o número com folga e refazer a foto, não o vídeo.
  PROVA: anúncio de Natal da MACAJU, 15 s, 24/11/2026 (arquivos no projeto Macaju)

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
- 2026-12-21 · canva-h3 · imagem2video · nota 0/30 (sem nota de som; 20 de 25 no resto)
  LIÇÃO: ação pequena em 3 segundos -> não se vê; uma ação por tomada, grande e lenta.
  PROVA: clipe da casa, 15 s, 4 tomadas (o encaixe da peça não apareceu)
- 2026-12-21 · canva-h3 · imagem2video · nota 0/30 (sem nota de som; 20 de 25 no resto)
  LIÇÃO: "sem letras" perto de máquina -> o modelo inventa adesivo; peça a superfície lisa ("plain unbranded smooth black surface, no stickers, no labels, no screen in view").
  PROVA: clipe da casa, a base da impressora saiu com adesivo falso
- 2026-12-21 · canva-h3 · som · nota 0/30 (sem nota)
  LIÇÃO: som gerado saiu a -23,5 LUFS -> baixo no celular; normalizar para -14 LUFS antes de postar.
  PROVA: medido no arquivo do clipe
- 2026-12-28 · wan2.2+seedvr2 · realismo · nota 0/30 (aprovado pelo Matheus, sem nota)
  LIÇÃO: aumento em blocos de 1 quadro -> vulto no rosto; blocos de 33 quadros com emenda de 3, depois cor 26% mais fraca, FILM a 32 qps e grão 0,012.
  PROVA: visual de celular aprovado em 28/12/2026
- 2026-12-29 · wan2.2 · video longo · nota 0/30 (sem nota)
  LIÇÃO: tomada longa perde o rosto -> cenas de 5 s com corte, cada uma da própria foto, do joelho ou da cintura para cima.
  PROVA: vídeo de 30 s com 6 cenas; 60 s não testado
- 2026-12-29 · lora · personagem · nota 0/30 (sem nota)
  LIÇÃO: traço único descrito em texto (pinta) -> se espalha; o traço vem da foto. E não treinar com foto feita pela própria LoRA.
  PROVA: personagem adulta criada por IA, 2.800 passos

As nove abaixo são do motor e do trecho do EP. 5 na placa grátis (30 e 31/12/2026, 14.3 e 16.4 a 16.6 do prompt), sem a nota de 30.

- 2026-12-31 · flux3-klein · imagem · nota 0/30 (sem nota)
  LIÇÃO: duas referências sem dizer o papel -> o traço e o personagem se misturam; escrever que a imagem 1 é só o traço e a imagem 2 é só o personagem.
  PROVA: motor/exemplos/rodada-4.json
- 2026-12-31 · wan2.2 · imagem2video · nota 0/30 (sem nota)
  LIÇÃO: o texto cita um rosto que não está na imagem -> aparece outra pessoa no meio do clipe; descrever só o que já se vê.
  PROVA: rodada 3, cena da fresta
- 2026-12-31 · wan2.2 · imagem2video · nota 0/30 (sem nota)
  LIÇÃO: cena de 5 s que começa com o rosto visível e tem uma ação só -> personagem firme até o fim.
  PROVA: rodada 3, quatro clipes do trecho do EP. 5
- 2026-12-31 · wan2.2-5b+longlive · video rapido · nota 0/30 (sem nota)
  LIÇÃO: modelo pequeno em 4 passos para ganhar tempo -> o rosto borra depois de 1 s; não vale a economia.
  PROVA: rodada 2
- 2026-12-31 · wan2.2 · tempo · nota 0/30 (sem nota)
  LIÇÃO: os dois modelos do Wan numa placa só -> troca de modelo a cada cena, 21 min; um em cada placa, 12 min.
  PROVA: rodadas 1 e 3, resumo.json
- 2026-12-31 · filmvfi+relayvsr · acabamento · nota 0/30 (sem nota)
  LIÇÃO: gerar em 544x960 e ampliar -> Full HD nítido em 2 min; gerar direto em 720x1280 passa de 50 min na T4.
  PROVA: rodadas 1 e 2
- 2026-12-31 · todos · personagem · nota 0/30 (sem nota)
  LIÇÃO: desenhar antes de conferir o roteiro -> o nome da personagem saiu trocado; ler o roteiro e ver o episódio oficial primeiro.
  PROVA: EP. 5, corrigido em 31/12/2026
- 2026-12-31 · todos · custo · nota 0/30 (sem nota)
  LIÇÃO: qualidade alta com 12 min por cena -> o Matheus pausou; dizer o tempo por minuto de vídeo pronto antes de montar o motor.
  PROVA: decisão dele em 31/12/2026
- 2026-12-31 · todos · suspense · nota 0/30 (sem nota)
  LIÇÃO: a ameaça aparece de corpo inteiro antes da revelação -> o susto perde força; mostrar só os pés pela fresta, escurecer e revelar tudo de uma vez.
  PROVA: opinião do Matheus sobre o trecho do EP. 5, 31/12/2026
- 2026-12-31 · flux3-klein · personagem · nota 0/30 (sem nota)
  LIÇÃO: treinar LoRA antes de testar a referência -> 40 min de placa para um resultado igual ou pior; testar primeiro quatro cenas só com o desenho de referência.
  PROVA: rodada da LoRA, quatro cenas com e sem treino
- 2026-12-31 · flux3-klein · lora · nota 0/30 (sem nota)
  LIÇÃO: quase todos os desenhos do treino no mesmo sótão -> o sótão aparece na cozinha e no quarto; variar o cenário do conjunto.
  PROVA: rodada da LoRA, cenas mesa e costas
- 2026-12-31 · todos · teste · nota 0/30 (sem nota)
  LIÇÃO: a sonda de memória provou uma imagem e o treino juntava três -> metade do teste caiu por falta de memória; ensaiar o pior caso, não o primeiro.
  PROVA: rodada da LoRA, lora_mae_512

As quatro abaixo são do teste de movimento que o Matheus aprovou (31/12/2026, 14.4 e 14.5 do prompt), sem a nota de 30.

- 2026-12-31 · desenho parado · movimento · nota 0/30 (sem nota)
  LIÇÃO: puxar e deformar a imagem para fingir vida -> ele odiou; corte entre planos, desenho em sequência e camada, sem deformar nada -> aprovado na primeira.
  PROVA: teste de 13,8 s, 16 planos, 31/12/2026
- 2026-12-31 · desenho parado · luz · nota 0/30 (sem nota)
  LIÇÃO: cena toda visível -> pouco mistério; 1 a 4 focos e 23% da luz no resto, aplicados depois, sem redesenhar -> aprovado.
  PROVA: 18 cenas do EP. 5 escurecidas com o mesmo desenho
- 2026-12-31 · todos · fala · nota 0/30 (sem nota)
  LIÇÃO: esticar a voz para caber na boca pronta -> reprovado, mesmo com a batida no quadro certo; a voz aprovada vem antes e a boca é feita para ela.
  PROVA: trecho de 18 s do EP. 5 com a voz nova da mãe
- 2026-12-31 · kit · conferência · nota 0/30 (sem nota)
  LIÇÃO: medir quadro preto só pela média -> cena escura com o rosto aceso reprovada; olhar também se sobra algum ponto claro.
  PROVA: `morfeu.py conferir` no teste aprovado
- 2026-12-31 · todos · fala em desenho parado · nota 0/30 (sem nota)
  LIÇÃO: boca tirada da voz e redesenhada por cima, sem esticar a imagem (`HERGE/kit/boca`) -> **aprovado pelo Matheus**, regra para todo vídeo novo; o "m" do fim da palavra não fecha os lábios.
  PROVA: comparação antes e depois com dois desenhos e um boneco 2D
- 2026-12-31 · GPT (imagem) · gesto de braço em desenho · nota 0/30 (sem nota)
  LIÇÃO: braço recortado girando no ombro -> reprovado ("bizarramente feia"); seis desenhos do corpo inteiro, três poses-chave numa imagem só e três do meio noutra, trocados sem dissolver -> **aprovado pelo Matheus** ("Movimentação perfeita"), regra para todo vídeo novo.
  PROVA: dois gestos refeitos no mesmo vídeo, vistos por ele antes e depois
