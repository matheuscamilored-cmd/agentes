# ECO · caderno de lições

Uma linha por lição: data · motor · voz · causa -> efeito · correção que funcionou. Lido no passo 0 de toda voz.

## Lições de base (do estudo, não provadas na casa)

- 24/12/2026 · Chatterbox pt-BR · — · frase por frase com 3 tomadas e escolher a de duração mais normal -> tomada com erro sai comprida ou cortada · usar a duração como filtro (guia VOZES_ABERTAS).
- 24/12/2026 · Chatterbox · — · exaggeration acima de 1 -> teatro · 0,6 a 0,8.
- 24/12/2026 · qualquer · — · som limpo de estúdio num vídeo "de celular" -> entrega a IA · filtro de celular do `voz_web_gratis_v1_0.py`.
- 24/12/2026 · Qwen3 VoiceDesign · — · descrição dá uma pessoa diferente a cada vez -> série inconsistente · guardar a referência e falar por ela.
- 04/2026 (teste do Akita) · Qwen3-TTS · — · pt-BR com entonação plana e ritmo uniforme · instrução de estilo e várias tomadas; o pago quando o canal pede.
- 30/12/2026 · VoxCPM2 · — · o cartão recomenda 1 a 3 gerações por resultado -> variação natural · tomadas por frase.

## Lições provadas na casa

- 30/12/2026 · VoxCPM2 e Qwen3 · três vozes · descrição com "gravado no celular" e "perto do fogão" -> chiado na amostra (21 a 35 dB) e em toda tomada · descrição só da voz, com "clean studio recording... no background noise", e piso de 38 dB na amostra.
- 30/12/2026 · Qwen3-TTS · narrador, Silas · fala com sotaque de Portugal (o Matheus ouviu, o medidor deu 0) · Chatterbox ou VoxCPM2 para falar.
- 30/12/2026 · Chatterbox · Silas · amostra com sotaque 0 -> texto longo escorrega (37 em 63 s) · amostra com 80 ou mais; frase curta com 3 a 4 tomadas, escolhida pelo sotaque.
- 30/12/2026 · Qwen3-TTS Base com a transcrição · narrador · perde a pessoa (parecença 0,29) enquanto o Chatterbox com a mesma amostra guarda (0,83) · nascer num motor, falar no Chatterbox. Só o timbre (`x_vector_only_mode`) não consertou.
- 30/12/2026 · Whisper · — · "39,90 reais", "3:17", "WhatsApp" e "pra" contavam como erro de leitura · o `conferir` agora iguala as formas faladas.
- 30/12/2026 · qualquer · narrador · "três e dezessete" ouvido como "treze e dezessete" · "três horas e dezessete" no `preparar`.
- 30/12/2026 · UTMOS · amiga, contadora · voz aguda, idosa ou rouca tira nota menor sem defeito · usar só para pegar defeito (piso 2,3).
- 30/12/2026 · qualquer · — · 14 caracteres por segundo para todas -> duração "estranha" em voz lenta · medir o ritmo na amostra (12 a 20) e passar em `--ritmo`.
- 15/12/2026 (Marmiteca) · ElevenLabs · Chef calmo · lote de falas curtas · uma geração por receita, com 3 s de pausa entre os passos, cortada pelo ffmpeg: 224 de 226 passos certos; o custo verdadeiro é o `price.credits` de cada geração, nunca o contador da conta.
- 30/12/2026 (relato de outra thread) · vozes grátis · personagem apresentadora · o Matheus reprovou as grátis e aprovou a Sofia, do ElevenLabs · para rosto que fala em vídeo, mostrar a grátis e a paga lado a lado antes de decidir.
