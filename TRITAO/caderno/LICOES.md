# TRITÃO · caderno de lições

Uma linha por lição: data · peça · causa -> efeito · correção. Lido no passo 0 de toda cena.

## O ouvido do Matheus (o que ele já disse)

- 16/12/2026 · terror flat · fundo contínuo "nem baixinho" -> recusado · só voz e efeito pontual, até ele pedir.
- 18/12/2026 · terror flat · água feita por conta -> "feio e pixelado" · gravação.
- 18/12/2026 · terror flat · rangido feito por conta -> "parece um pum" · gravação, sem grave abaixo de 150 Hz.
- 30/12/2026 · A Moça do Teto · "Eu quero efeitos sonoros mais realistas" -> nasceu este agente.
- 31/12/2026 · A Moça do Teto EP. 5 · passos, rangidos, som da abertura e do lugar -> **aprovados**: "a sonoplastia tá boa, os sons entregam" · manter esse tipo de gravação.
- 31/12/2026 · A Moça do Teto EP. 5 · som marcado pelo segundo -> "não estão batendo na hora certa" · quadro a quadro, com o número do quadro na pista (vira regra a pedido dele).
- 31/12/2026 · A Moça do Teto EP. 5 · fala inteira solta em cima da boca -> "nem bateu com a boca dela" · a boca precisa ser feita para a voz (regra completa logo abaixo).
- 31/12/2026 · A Moça do Teto EP. 5 · respiração do menino repetida -> "faz uma vez só (...) depois tampando a boca" · uma por cena, e silêncio.
- 31/12/2026 · A Moça do Teto EP. 5 · som em todo canto -> "pode acabar prejudicando todo o suspense" · tirar.
- 31/12/2026 · A Moça do Teto EP. 5 · a mulher inteira antes da hora -> "mostrar só os pés dela, porque aí o suspense ia ser maior" · o pedaço, a mão, o escuro e então tudo.
- 31/12/2026 · A Moça do Teto EP. 5 · voz da mãe -> vai mudar (as vozes dos vídeos serão refeitas) · entregar a fala separada, com o `boca.json`.
- 31/12/2026 · A Moça do Teto EP. 5 · boca de outro clipe remontada em volta da voz nova, com erro menor que um quadro -> **reprovado**: "sempre criar o movimento da boca para a voz, não a voz para o movimento da boca" · voz aprovada, folha da boca, e só então a imagem do rosto.
- 31/12/2026 · A Moça do Teto EP. 5 · quadros segurados em cada pisada para o som bater -> **reprovado**: "O som tem que acompanhar o passo, não o passo acompanhar o som" · andar contínuo, som em cada pisada.
- 31/12/2026 · A Moça do Teto EP. 5 · chiado quando a tela do celular acende -> **reprovado**: "não faz esse chiado, faz um barulho de notificação" · o som que a pessoa já lembra daquele objeto (9.1).
- 31/12/2026 · A Moça do Teto EP. 5 · chiado quando a tela do celular acende -> **reprovado**: "não faz esse chiado, faz um barulho de notificação" · o som que a pessoa já lembra daquele objeto (9.1).
- 31/12/2026 · A Moça do Teto EP. 5 · chiado quando a tela do celular acende -> **reprovado**: "não faz esse chiado, faz um barulho de notificação" · o som que a pessoa já lembra daquele objeto (9.1).

## Lições provadas na casa (medidas; o ouvido dele ainda vai dizer)

- 30/12/2026 · A Chamada EP. 1 · pancada exatamente na palavra "curvado" -> fundo 0 dB contra a fala, reprovado · bater 0,05 s antes, baixar o grave e deixar a cauda ceder: 4 dB de folga.
- 30/12/2026 · A Chamada EP. 1 · grave forte junto do osso -> a máquina deixou de reconhecer o osso (0,52 para 0,17) · grave 10 dB abaixo do médio.
- 30/12/2026 · A Chamada EP. 1 · gravação baixa de batida no vidro -> nota 0,03 por causa do chiado · `limpa: true`: 0,20.
- 30/12/2026 · A Chamada EP. 1 · som fraco para "virar a câmera" (nota 0,01) -> tirado, e a cena ficou melhor em silêncio · na dúvida, tirar.
- 30/12/2026 · A Chamada EP. 1 · baque de colchão perdia 20 dB no celular -> trocado por queda de corpo com médio.
- 30/12/2026 · A Chamada EP. 1 · horário do arquivo de eventos 0,2 s antes de a mão aparecer no vidro -> acertado pelos quadros de dez por segundo.
- 30/12/2026 · A Chamada EP. 1 · passo solto de chinelo -> curto demais para a máquina (0,14 em qualquer trecho) · conferir pelo desenho e pelo ouvido dele.
- 30/12/2026 · busca · "tecido", "papelão" e "mão no vidro" quase não existem no catálogo -> BigSoundBank ou Sonniss; a mão saiu com duas camadas.
- 31/12/2026 · A Moça do Teto EP. 5 · passo marcado quando o pé começa a descer -> o som chega antes de o pé encostar · marcar o quadro em que o pé para.
- 31/12/2026 · A Moça do Teto EP. 5 · subir o nível do susto -> não ficou mais forte que a fala, o limitador devolve · somar as camadas num som só, apertado 8 dB (`somar`).
- 31/12/2026 · A Moça do Teto EP. 5 · estalo seco no AAC padrão do ffmpeg -> pico de +1,8 dB no MP4 · codificador `fast` e medir o arquivo pronto (o `mixar` já faz).
- 31/12/2026 · A Moça do Teto EP. 5 · fala com 1,0 s para uma boca de 1,4 s -> precisava esticar 1,5 a 1,8 vez · *(corrigida na v1.2: a voz não se adapta; a boca é que é feita para ela).*
- 31/12/2026 · A Moça do Teto EP. 5 · o arranhar das unhas começa baixo na gravação -> só se ouvia 128 ms depois do quadro · cortar o começo fraco (51 ms).
- 31/12/2026 · pasta do projeto na nuvem · põe metadado nos arquivos -> a prova de licença dava "o arquivo mudou" · ficha com a digital do som (`digital`).
- 31/12/2026 · kit · a voz nova tinha uma pausa de 0,24 s entre as palavras e o `trocar` jogava o "v" para dentro dela -> achar as pausas e pôr entre as palavras (`palavra` no `boca.json`).
- 31/12/2026 · vibração de celular · 403565 e outras quatro -> perdem de 11 a 42 dB no alto-falante pequeno · 393465 ou 341870 (4 e 6 dB), ou um toque junto.
- 31/12/2026 · busca · "notificação" -> trazia sino de vento, porque o verbete pedia sino · verbete por rótulo de toque.
- 31/12/2026 · ouvido de máquina · `tokenizers` 1.0 -> parou de abrir · instalar `"tokenizers<1"`.
- 31/12/2026 · boca · sons marcados à mão no espectro -> `HERGE/kit/boca/` acha sozinho, e a boca foi **aprovada** · 16.1.
- 31/12/2026 · boca · "m" do fim (vem, tem, alguém) fechando os lábios -> errado no português do Brasil · só fecha o "m" que começa sílaba.
- 31/12/2026 · vibração de celular · 403565 e outras quatro -> perdem de 11 a 42 dB no alto-falante pequeno · 393465 ou 341870 (4 e 6 dB), ou um toque junto.
- 31/12/2026 · busca · "notificação" -> trazia sino de vento, porque o verbete pedia sino · verbete por rótulo de toque.
- 31/12/2026 · ouvido de máquina · `tokenizers` 1.0 -> parou de abrir · instalar `"tokenizers<1"`.
- 31/12/2026 · boca · sons marcados à mão no espectro -> `HERGE/kit/boca/` acha sozinho, e a boca foi **aprovada** · 16.1.
- 31/12/2026 · boca · "m" do fim (vem, tem, alguém) fechando os lábios -> errado no português do Brasil · só fecha o "m" que começa sílaba.
- 31/12/2026 · vibração de celular · 403565 e outras quatro -> perdem de 11 a 42 dB no alto-falante pequeno · 393465 ou 341870 (4 e 6 dB), ou um toque junto.
- 31/12/2026 · busca · "notificação" -> trazia sino de vento, porque o verbete pedia sino · verbete por rótulo de toque.
- 31/12/2026 · ouvido de máquina · `tokenizers` 1.0 -> parou de abrir · instalar `"tokenizers<1"`.
- 31/12/2026 · boca · sons marcados à mão no espectro -> `HERGE/kit/boca/` acha sozinho, e a boca foi **aprovada** · 16.1.
- 31/12/2026 · boca · "m" do fim (vem, tem, alguém) fechando os lábios -> errado no português do Brasil · só fecha o "m" que começa sílaba.
- 01/01/2027 · mixagem · vídeo de terror pronto · fundo sujo -> "Tem um chiado por trás do áudio. Um craquelar" · som limpo vira regra (9.2, v1.4); causa em busca, o que limpar entra aqui.
- 01/01/2027 · mixagem · o chiado do vídeo de terror · procurar na pausa -> não achava: estava por baixo das vogais, dentro da voz · medir atrás da vogal (9.2, v1.5); medido, falta o ouvido dele.
- 01/01/2027 · efeitos · `pagerustle`, `indoor-stairway-footsteps` e `opening-old` -> fundo sujo que soava como craquelado · não usar; `evil-exhale`, só filtrado.
- 01/01/2027 · ffmpeg · mono para estéreo com `-ac 2` -> 3 dB a menos e o limitador puxando o chiado · `pan=stereo|c0=c0|c1=c0`.
- 01/01/2027 · voz com chiado dentro · filtro na fala pronta ou regravação a partir da amostra limpa -> ele escolheu a regravada · devolver ao ECO antes de filtrar (9.2, v1.6).
