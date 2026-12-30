# ECO · medidas da casa (30/12/2026)

Substitui a seção E da base `ECO_base_2026_12_30.md`. Três vozes inventadas (narrador, amiga, contadora), textos com preço, hora, WhatsApp e etiqueta. Leitura pelo faster-whisper large-v3, naturalidade pelo UTMOS, parecença pelo ECAPA, sotaque pelo `kit/sotaque.py`.

## Rodadas (Kaggle, 2x T4, grátis)

| | Rodada 1 | Rodada 2 |
|---|---|---|
| Tempo total | 28,8 min | 41,6 min |
| Tomadas medidas | 150 | 195 (45 de uma variação do Qwen que não serviu) |
| Amostras por voz | 3 | 5 |
| Etapas com falha | 0 | 0 |

## Rodada 2, a melhor tomada de cada frase

| Voz | Chatterbox | VoxCPM2 | Kokoro (voz pronta) |
|---|---|---|---|
| Narrador: nota | 90 | 88 | 89 |
| Amiga: nota | 88 | 84 | 88 |
| Contadora: nota | 92 | 82 | 87 |
| Sotaque do áudio final | 91 a 100 | 100 | 100 |
| Leitura errada | nenhuma | nenhuma | nenhuma |
| Naturalidade (mediana das tomadas) | 3,65 a 3,98 | 2,38 a 3,32 | 3,32 a 3,87 |
| Parecença com a amostra (mediana) | 0,79 a 0,83 | 0,71 a 0,84 | 0,72 a 0,83 |
| Trabalho por segundo de voz, T4 | 1,1 s | 2,5 s | 0,06 s |

Qwen3-TTS falando: naturalidade 4,0 a 4,3 (a maior), sotaque 0 no narrador, 78 na amiga e 100 na contadora, mudando de tomada para tomada (de 0 a 100 na mesma voz), e parecença 0,29 no narrador (vira outra pessoa).

## Amostras (24 do VoxCPM2 e 24 do Qwen, contando as duas rodadas)

| | VoxCPM2 | Qwen3 VoiceDesign |
|---|---|---|
| Sotaque 80 ou mais | 23 de 24 | 3 de 24 |
| Fundo (rodada 2) | 15 a 87 dB (ruim em voz de mulher jovem e idosa) | 44 a 105 dB |

## Estúdio de Voz do PC (GTX 1050 Ti)

- Chatterbox pelo kit: 8,8 s de voz em 36 s de trabalho, com o modelo já aberto (cerca de 4 s por segundo de voz em frase curta; 2,9 s em texto longo).
- Sotaque das 15 amostras da biblioteca (todas nascidas no Qwen): Silas, Damião, Duda, A Moça e Teco 0; Seu Anselmo 1; Helena 16; Caio 25; Clara 37; Álvaro 50; Regina e Dona Zélia 60; Brutus 67; Lara 75; Bia 80.
- Silas, cena de 63 s no Chatterbox: sotaque 37, com trechos inteiros em 0 e outros em 100. Frases de até 6 s: 5 de 8 tomadas em 100 (as outras 50, 50 e 0).
- Terceira rodada, só no PC, em blocos de ideia (Bento, Lívia e Dona Cida; 9 blocos, 27 tomadas em 17 min, cerca de 3 s de trabalho por segundo de voz). Uma pausa solta em 3 tomadas, nenhuma com duas. Sotaque 100 em 24 das 27 (as outras 99, 83 e 50). Duração estranha em 2.
- Escolher só pelo sotaque e pela duração pegou, em 1 dos 9 blocos, uma tomada com palavra comida (Dona Cida, "Quando eu era" virou "Quando era"), e em outro uma tomada em dúvida (o Whisper small ouviu "uma noite" numa passada e "numa noite" na outra): por isso o `estudio_pc.py` passou a conferir as palavras. Depois da conferência, os 9 blocos escolhidos ficaram com 0% de erro.
- O sotaque da fala montada pode cair na emenda mesmo com cada tomada em 100 (Bento: 82 com uma tomada, 92 com outra do mesmo bloco): meça também a fala inteira.
