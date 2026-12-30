# Kit do ECO

`python3 eco.py --testar` (131 conferências, sem rede). Python 3.8+ da biblioteca padrão; o ffmpeg só para rodar os
comandos que ele monta. Lê as receitas em `../receitas/`.

Fluxo de uma voz:

1. `python3 eco.py preparar roteiro.txt --motor chatterbox > plano.json`
2. Gerar 3 a 5 tomadas de cada fala do plano (Kaggle, PC, Space ou conector), nomeadas `f<i>_t<k>.wav`.
3. Transcrever cada tomada com o faster-whisper e medir semelhança e UTMOS; montar `tomadas.json`
   (`[{"frase": 1, "arquivo": "f1_t1.wav", "wer": 0.0, "sim": 0.83, "mos": 4.1, "dur": 3.2, "dur_esperada": 3.0}]`;
   o `wer` sai de `python3 eco.py conferir "texto" "ouvido"`).
4. `python3 eco.py escolher tomadas.json > escolhidas.json` (refazer o que vier com `"refazer": true`).
5. Pôr a `pausa_depois` do plano em cada escolhida e `python3 eco.py juntar escolhidas.json --saida voz.wav`.
6. `python3 eco.py volume voz.wav reels final.wav`.

O kit não gera voz, não ouve e não chama rede nenhuma.
