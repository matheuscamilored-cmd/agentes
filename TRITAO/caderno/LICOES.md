# TRITÃO · caderno de lições

Uma linha por lição: data · peça · causa -> efeito · correção. Lido no passo 0 de toda cena.

## O ouvido do Matheus (o que ele já disse)

- 16/12/2026 · terror flat · fundo contínuo "nem baixinho" -> recusado · só voz e efeito pontual, até ele pedir.
- 18/12/2026 · terror flat · água feita por conta -> "feio e pixelado" · gravação.
- 18/12/2026 · terror flat · rangido feito por conta -> "parece um pum" · gravação, sem grave abaixo de 150 Hz.
- 30/12/2026 · A Moça do Teto · "Eu quero efeitos sonoros mais realistas" -> nasceu este agente.
- 31/12/2026 · A Moça do Teto EP. 5 · passos, rangidos, som da abertura e do lugar -> **aprovados**: "a sonoplastia tá boa, os sons entregam" · manter esse tipo de gravação.
- 31/12/2026 · A Moça do Teto EP. 5 · som marcado pelo segundo -> "não estão batendo na hora certa" · quadro a quadro, com o número do quadro na pista (vira regra a pedido dele).
- 31/12/2026 · A Moça do Teto EP. 5 · fala inteira solta em cima da boca -> "nem bateu com a boca dela" · cada som da fala no quadro da boca.
- 31/12/2026 · A Moça do Teto EP. 5 · respiração do menino repetida -> "faz uma vez só (...) depois tampando a boca" · uma por cena, e silêncio.
- 31/12/2026 · A Moça do Teto EP. 5 · som em todo canto -> "pode acabar prejudicando todo o suspense" · tirar.
- 31/12/2026 · A Moça do Teto EP. 5 · a mulher inteira antes da hora -> "mostrar só os pés dela, porque aí o suspense ia ser maior" · o pedaço, a mão, o escuro e então tudo.
- 31/12/2026 · A Moça do Teto EP. 5 · voz da mãe -> vai mudar (as vozes dos vídeos serão refeitas) · entregar a fala separada, com o `boca.json`.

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
- 31/12/2026 · A Moça do Teto EP. 5 · fala com 1,0 s para uma boca de 1,4 s -> precisa esticar 1,5 a 1,8 vez · pedir ao ECO a fala no tamanho da boca.
- 31/12/2026 · A Moça do Teto EP. 5 · o arranhar das unhas começa baixo na gravação -> só se ouvia 128 ms depois do quadro · cortar o começo fraco (51 ms).
- 31/12/2026 · pasta do projeto na nuvem · põe metadado nos arquivos -> a prova de licença dava "o arquivo mudou" · ficha com a digital do som (`digital`).
