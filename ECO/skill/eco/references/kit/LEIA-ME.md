# Kit do ECO

`python3 eco.py --testar` (157 conferências, sem rede). Python 3.8+ da biblioteca padrão; o ffmpeg só para rodar os
comandos que ele monta. Lê as receitas em `../receitas/`.

Fluxo de uma voz:

1. `python3 eco.py preparar roteiro.txt --motor chatterbox > plano.json` (junta as frases em blocos de ideia de até 170
   letras; `--bloco 0` volta ao frase por frase)
2. Gerar 3 a 5 tomadas de cada fala do plano (Kaggle, PC, Space ou conector), nomeadas `f<i>_t<k>.wav`.
3. Transcrever cada tomada com o faster-whisper e medir semelhança, UTMOS e sotaque (`sotaque.py --json`); montar `tomadas.json`
   (`[{"frase": 1, "arquivo": "f1_t1.wav", "wer": 0.0, "sim": 0.83, "mos": 4.1, "sotaque": 100, "dur": 3.2, "dur_esperada": 3.0}]`;
   o `wer` sai de `python3 eco.py conferir "texto" "ouvido"`).
4. `python3 eco.py escolher tomadas.json > escolhidas.json` (refazer o que vier com `"refazer": true`).
5. Pôr a `pausa_depois` do plano em cada escolhida e `python3 eco.py juntar escolhidas.json --saida voz.wav`.
6. `python3 eco.py volume voz.wav reels final.wav`.

O `eco.py` não gera voz, não ouve e não chama rede nenhuma.

Outros dois programas:

- `sotaque.py`: 100 Brasil, 0 Portugal. Pede torch, transformers e librosa, e o modelo (378 MB, Apache-2.0) em
  `../modelos/sotaque/` ou na pasta de `SOTAQUE_MODELO`. O modelo nunca entra no repositório.
- `estudio_pc.py`: roda no PC do Matheus e fala pelo Estúdio de Voz (`D:\Estudio de Voz`), com o vigia do PC, as palavras conferidas, o sotaque e a
  escolha da tomada. Instalado em `C:\Users\mathe\kaggle-estudio\eco-kit\kit\`. Pasta em outro lugar: `ESTUDIO_DE_VOZ`.
- `atuacao.py` (desde a v1.3): diz se um sussurro é sussurro mesmo (`sussurro fala.wav`), mede tom, melodia, volume e sílabas por segundo (`medir`) e
  compara cada tomada com a fala neutra da mesma voz (`contra neutra.wav fala.wav`). Pede numpy e ffmpeg. Não diz se a emoção convence.
- `pronuncia/` (desde a v1.8): confere a pronúncia brasileira palavra por palavra e faz o sussurro padrão da casa. Uso e o que instalar no `LEIA-ME.md` de lá.
- `limpeza/` (desde 01/01/2027): `limpa.py` mede e tira o chiado de trás da vogal, o estalinho e o S que espirra. O padrão aprovado é limpar a **amostra** e gravar a partir dela; filtrar a fala pronta é reserva. Passo a passo no `LEIA-ME.md` de lá.
- `partitura/` (desde a v1.9): o roteiro marcado (emoção, palavra forte, respiro, silêncio) vira gravação. `partitura.py` confere o roteiro e monta a lista, `grava.py` grava no VoxCPM2, `escolhe.py` mede e escolhe, `monta.py` junta com as pausas escritas. Passo a passo no `LEIA-ME.md` de lá.
- `emocao/` (desde a v1.11): `pausa.py` refaz pausa, ritmo, tom e volume por trecho (medo e suspense aprovados) e `brilho.py` dá o acabamento do sussurro. Receitas em JSON e uso no `LEIA-ME.md` de lá.
